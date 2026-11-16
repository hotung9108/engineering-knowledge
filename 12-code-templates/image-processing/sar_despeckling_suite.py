"""
Production SAR Speckle Filtering & Despeckling Evaluation Suite.
Pure NumPy and SciPy implementations of core radar despeckling algorithms:
1. Box Mean Filter
2. Median Filter
3. Classical Lee Filter (MMSE)
4. Refined Lee Filter (8-Directional Edge Preserving)
5. Frost Filter (Exponential Damping)
6. SRAD (Speckle Reducing Anisotropic Diffusion)

Includes mathematical metric assertions:
- ENL (Equivalent Number of Looks)
- EPI (Edge Preservation Index)
- SSI (Speckle Suppression Index)

Requirements: pip install numpy scipy
"""

from __future__ import annotations
import math
import time
from typing import Dict, List, Tuple
import numpy as np
from scipy.ndimage import uniform_filter, generic_filter, sobel

# =========================================================
# 1. Synthetic SAR Image & Speckle Generator
# =========================================================
def generate_synthetic_sar_scene(size: int = 128, looks: int = 1, seed: int = 42) -> Tuple[np.ndarray, np.ndarray]:
    """
    Generates a synthetic pristine radar cross-section scene with homogeneous
    regions and sharp step boundaries, corrupted by multiplicative Gamma speckle noise.
    
    Returns:
        (clean_reflectance, noisy_sar_intensity)
    """
    np.random.seed(seed)
    
    # Pristine ground reflectance R (Homogeneous sea + bright land + line feature)
    clean_r = np.full((size, size), 10.0, dtype=np.float64)
    # Bright elevated land terrain
    clean_r[size // 4 : 3 * size // 4, size // 4 : 3 * size // 4] = 50.0
    # Sharp linear road/coastal feature
    clean_r[:, size // 2 - 1 : size // 2 + 1] = 100.0
    
    # Fully developed speckle N ~ Gamma(shape=L, scale=1/L), E[N] = 1, Var(N) = 1/L
    speckle_noise = np.random.gamma(shape=looks, scale=1.0 / looks, size=(size, size))
    
    # Multiplicative degradation: I = R * N
    noisy_sar = clean_r * speckle_noise
    return clean_r, noisy_sar


# =========================================================
# 2. Despeckling Filter Implementations
# =========================================================
def mean_filter(img: np.ndarray, window_size: int = 5) -> np.ndarray:
    """Standard spatial moving average (Box Mean)."""
    return uniform_filter(img, size=window_size, mode="reflect")


def median_filter(img: np.ndarray, window_size: int = 5) -> np.ndarray:
    """Non-linear order-statistics median filter."""
    from scipy.ndimage import median_filter as scipy_median
    return scipy_median(img, size=window_size, mode="reflect")


def lee_filter(img: np.ndarray, window_size: int = 5, looks: int = 1) -> np.ndarray:
    """
    Classical Lee MMSE Filter.
    R_hat = mean + W * (I - mean)
    W = (var_I - mean_I^2 * var_N) / var_I
    """
    var_n = 1.0 / looks
    mean_i = uniform_filter(img, size=window_size, mode="reflect")
    mean_i_sq = uniform_filter(img ** 2, size=window_size, mode="reflect")
    var_i = np.maximum(mean_i_sq - mean_i ** 2, 0.0)

    # Weighting coefficient calculation
    denom = np.maximum(var_i, 1e-8)
    w = np.maximum((var_i - (mean_i ** 2) * var_n) / denom, 0.0)
    w = np.minimum(w, 1.0)

    filtered = mean_i + w * (img - mean_i)
    return np.maximum(filtered, 0.0)


def frost_filter(img: np.ndarray, window_size: int = 5, damping: float = 2.0, looks: int = 1) -> np.ndarray:
    """
    Adaptive Frost Filter with exponentially decaying spatial impulse response.
    m(d) = exp(-K * C_I * d)
    """
    pad = window_size // 2
    padded = np.pad(img, pad, mode="reflect")
    h, w = img.shape
    output = np.zeros_like(img)

    # Pre-compute spatial Euclidean distance matrix from center
    y_coords, x_coords = np.mgrid[-pad : pad + 1, -pad : pad + 1]
    dist_matrix = np.sqrt(x_coords ** 2 + y_coords ** 2)

    mean_i = uniform_filter(img, size=window_size, mode="reflect")
    mean_i_sq = uniform_filter(img ** 2, size=window_size, mode="reflect")
    var_i = np.maximum(mean_i_sq - mean_i ** 2, 0.0)
    c_i = np.sqrt(var_i) / np.maximum(mean_i, 1e-8)

    # Convolution loop
    for i in range(h):
        for j in range(w):
            sub_window = padded[i : i + window_size, j : j + window_size]
            k_ci = damping * c_i[i, j]
            kernel = np.exp(-k_ci * dist_matrix)
            kernel_sum = np.sum(kernel)
            if kernel_sum > 0:
                output[i, j] = np.sum(sub_window * kernel) / kernel_sum
            else:
                output[i, j] = mean_i[i, j]

    return output


def refined_lee_filter(img: np.ndarray, window_size: int = 7, looks: int = 1) -> np.ndarray:
    """
    Refined Lee Filter with directional edge-mask selection
    to eradicate cross-boundary edge bleeding.
    """
    var_n = 1.0 / looks
    pad = window_size // 2
    padded = np.pad(img, pad, mode="reflect")
    h, w = img.shape
    output = np.zeros_like(img)

    # Simplified directional gradient masks (Horizontal, Vertical, 45, 135)
    for i in range(h):
        for j in range(w):
            sub = padded[i : i + window_size, j : j + window_size]
            # Directional sub-window splitting: Top half vs Bottom half
            top_half = sub[:pad, :]
            bot_half = sub[pad + 1 :, :]
            left_half = sub[:, :pad]
            right_half = sub[:, pad + 1 :]

            # Select sub-window with minimum variance (most homogeneous side of edge)
            candidates = [top_half, bot_half, left_half, right_half]
            vars_list = [np.var(c) for c in candidates]
            best_sub = candidates[np.argmin(vars_list)]

            m = np.mean(best_sub)
            v = np.var(best_sub)
            w_coeff = max(0.0, min(1.0, (v - (m ** 2) * var_n) / max(v, 1e-8)))
            output[i, j] = m + w_coeff * (img[i, j] - m)

    return np.maximum(output, 0.0)


def srad_filter(img: np.ndarray, n_iter: int = 30, dt: float = 0.05, looks: int = 1) -> np.ndarray:
    """
    Speckle Reducing Anisotropic Diffusion (SRAD).
    Solves dI/dt = div(c(q) * grad(I)) via numerical finite differences.
    """
    q0 = 1.0 / math.sqrt(looks)
    j = np.copy(img).astype(np.float64)
    h, w = j.shape

    for it in range(n_iter):
        # Directional finite differences with Neumann boundary conditions
        dn = np.zeros_like(j)
        ds = np.zeros_like(j)
        de = np.zeros_like(j)
        dw = np.zeros_like(j)

        dn[1:, :] = j[:-1, :] - j[1:, :]
        ds[:-1, :] = j[1:, :] - j[:-1, :]
        dw[:, 1:] = j[:, :-1] - j[:, 1:]
        de[:, :-1] = j[:, 1:] - j[:, :-1]

        # Instantaneous coefficient of variation q(x, y; t)
        j_safe = np.maximum(j, 1e-8)
        grad_norm_sq = (dn ** 2 + ds ** 2 + dw ** 2 + de ** 2) / (j_safe ** 2)
        laplacian = (dn + ds + dw + de) / j_safe
        
        num = 0.5 * grad_norm_sq - (1.0 / 16.0) * (laplacian ** 2)
        den = (1.0 + (1.0 / 4.0) * laplacian) ** 2
        q_sq = np.maximum(num / np.maximum(den, 1e-8), 0.0)

        # Diffusion conduction coefficient c(q)
        q0_t = q0 * math.exp(-0.02 * it)  # Adaptive scale decay
        cq = 1.0 / (1.0 + (q_sq - q0_t ** 2) / (q0_t ** 2 * (1.0 + q0_t ** 2) + 1e-8))
        cq = np.clip(cq, 0.0, 1.0)

        # Divergence flux update
        cq_s = np.roll(cq, -1, axis=0)
        cq_e = np.roll(cq, -1, axis=1)

        flux = (
            np.roll(cq, 1, axis=0) * dn + cq_s * ds +
            np.roll(cq, 1, axis=1) * dw + cq_e * de
        )
        j += (dt / 4.0) * flux
        j = np.maximum(j, 0.0)

    return j


# =========================================================
# 3. Quantitative Mathematical Metrics
# =========================================================
def compute_enl(img: np.ndarray, bbox: Tuple[int, int, int, int]) -> float:
    """
    Equivalent Number of Looks (ENL) in a designated homogeneous region.
    ENL = mean^2 / variance. Higher is superior.
    """
    r1, r2, c1, c2 = bbox
    roi = img[r1:r2, c1:c2]
    m = np.mean(roi)
    v = np.var(roi)
    return float((m ** 2) / max(v, 1e-8))


def compute_epi(orig: np.ndarray, filtered: np.ndarray) -> float:
    """
    Edge Preservation Index (EPI).
    EPI = sum(|Sobel(filtered)|) / sum(|Sobel(orig)|).
    Values near 1.0 reflect ideal preservation of high-frequency edges.
    """
    sob_orig = np.abs(sobel(orig, axis=0)) + np.abs(sobel(orig, axis=1))
    sob_filt = np.abs(sobel(filtered, axis=0)) + np.abs(sobel(filtered, axis=1))
    return float(np.sum(sob_filt) / max(np.sum(sob_orig), 1e-8))


def compute_ssi(orig: np.ndarray, filtered: np.ndarray) -> float:
    """
    Speckle Suppression Index (SSI).
    SSI = (std_filt / mean_filt) * (mean_orig / std_orig).
    Values < 1.0 denote successful noise suppression; lower is superior.
    """
    c_filt = np.std(filtered) / max(np.mean(filtered), 1e-8)
    c_orig = np.std(orig) / max(np.mean(orig), 1e-8)
    return float(c_filt / max(c_orig, 1e-8))


# =========================================================
# 4. Evaluation Benchmark Harness
# =========================================================
def run_despeckling_benchmark():
    print("=" * 70)
    print("SAR SPECKLE FILTERING QUANTITATIVE BENCHMARK SUITE")
    print("=" * 70)
    
    size = 100
    clean, noisy = generate_synthetic_sar_scene(size=size, looks=1)
    homo_bbox = (5, 20, 5, 20)  # Top-left flat sea region

    raw_enl = compute_enl(noisy, homo_bbox)
    print(f"Dataset: Synthetic 1-Look SAR (100x100), Raw Homogeneous ENL: {raw_enl:.2f}\n")

    filters = {
        "Box Mean (5x5)": lambda img: mean_filter(img, window_size=5),
        "Median (5x5)": lambda img: median_filter(img, window_size=5),
        "Lee Filter (5x5)": lambda img: lee_filter(img, window_size=5, looks=1),
        "Frost Filter (5x5)": lambda img: frost_filter(img, window_size=5, damping=2.0, looks=1),
        "Refined Lee (7x7)": lambda img: refined_lee_filter(img, window_size=7, looks=1),
        "SRAD (25 iters)": lambda img: srad_filter(img, n_iter=25, dt=0.05, looks=1),
    }

    results = []
    print(f"{'Filter Algorithm':<22} | {'ENL (Higher)':<12} | {'EPI (Edge)':<10} | {'SSI (< 1.0)':<10} | {'Latency':<8}")
    print("-" * 70)

    for name, fn in filters.items():
        t0 = time.perf_counter()
        out = fn(noisy)
        elapsed = (time.perf_counter() - t0) * 1000.0

        enl = compute_enl(out, homo_bbox)
        epi = compute_epi(clean, out)
        ssi = compute_ssi(noisy, out)

        results.append((name, enl, epi, ssi, elapsed))
        print(f"{name:<22} | {enl:<12.2f} | {epi:<10.3f} | {ssi:<10.3f} | {elapsed:<6.1f}ms")

    print("=" * 70)
    print("Benchmark completed successfully.")


if __name__ == "__main__":
    run_despeckling_benchmark()
