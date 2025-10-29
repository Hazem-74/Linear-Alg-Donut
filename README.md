# Linear Alg Donut

This repository contains a collection of Python projects exploring concepts in linear algebra, 3D/4D projections, and basic cryptography. It features a graphical user interface for the Hill cipher, a real-time visualization of a 4D hypercube (tesseract), and an ASCII art animation of a spinning 3D torus (donut).

## Table of Contents

-   [Features](#features)
-   [Project Structure](#project-structure)
    -   [`Linear_Project.py`](#linear_projectpy)
    -   [`tesseract.py`](#tesseractpy)
    -   [`Donut.py`](#donutpy)
-   [Requirements](#requirements)
-   [Installation](#installation)
-   [How to Run](#how-to-run)
-   [Usage Examples](#usage-examples)
-   [Contributing](#contributing)
-   [License](#license)

## Features

*   **Hill Cipher Implementation:** Encrypt and decrypt messages using the classical Hill cipher with a Tkinter GUI.
*   **4D Hypercube Visualization:** Real-time interactive projection of a tesseract from 4D to 2D, featuring rotations in multiple planes and dynamic coloring using Pygame.
*   **ASCII Art Torus Animation:** A spinning 3D torus rendered as ASCII characters, demonstrating perspective projection, Z-buffering, and luminance calculation, also with dynamic coloring via Pygame.

## Project Structure

### `Linear_Project.py`

This file implements the Hill cipher encryption and decryption algorithm and provides a simple graphical user interface (GUI) using Tkinter.

*   **Purpose:** To demonstrate a polygraphic substitution cipher using linear algebra concepts (matrix multiplication, modular inverse) and provide an interactive tool for encryption/decryption.
*   **Methods & Logic:**
    *   `string_to_matrix(text, n)`: Converts input text into a numeric matrix, where each character (A-Z) is mapped to 0-25. Spaces are removed, and the matrix is padded with zeros if the text length is not a multiple of `n` (the key matrix dimension).
    *   `matrix_to_string(matrix)`: Converts a numeric matrix back into an uppercase string.
    *   `mod_inverse(matrix, modulus)`: Calculates the modular inverse of a given square matrix modulo 26. This is crucial for decryption. It relies on finding the modular inverse of the matrix's determinant and multiplying it by the adjugate matrix. Raises `ValueError` if the matrix is not invertible modulo 26.
    *   `hill_cipher_encrypt(plaintext, key)`: Takes plaintext and a square key matrix (e.g., `[[6, 24], [13, 16]]`), converts the plaintext to a matrix, performs matrix multiplication with the key matrix modulo 26, and converts the result back to ciphertext.
    *   `hill_cipher_decrypt(ciphertext, key)`: Takes ciphertext and the original key matrix, computes the modular inverse of the key, performs matrix multiplication with the ciphertext matrix modulo 26, and converts the result back to plaintext.
    *   **GUI:** A Tkinter window allows users to input plaintext/ciphertext and a key matrix (as a Python list of lists). Buttons trigger encryption or decryption, displaying the result in a message box.

### `tesseract.py`

This script visualizes a 4D hypercube (tesseract) projected into 2D space, demonstrating 4D rotations and perspective projection using Pygame.

*   **Purpose:** To illustrate the concept of higher-dimensional objects and their projection into lower dimensions, specifically a tesseract rotating in 4D space.
*   **Methods & Logic:**
    *   **4D Points:** Defines 16 points representing the vertices of a tesseract in 4D Cartesian coordinates `[x, y, z, w]`.
    *   `rotations_3d()` & `rotations_4d()`: Generates various rotation matrices (3x3 for 3D rotations, 4x4 for 4D rotations) that can be applied to the points. Rotations are parameterized by a global `angle` variable for animation.
    *   `projection(rotation_axis, rotation_plane, rotation_4D, rotation_tesseract)`:
        *   For each 4D vertex, it applies a sequence of 4D rotations.
        *   Performs a perspective projection from 4D to 3D (`w` component is used for distance calculation).
        *   Applies an additional 3D rotation (`tesseract_rotation`).
        *   Performs another perspective projection from 3D to 2D (`z` component is used for distance calculation).
        *   Scales and translates the final 2D coordinates to fit the Pygame window.
    *   `hsv2rgb(h, s, v)`: Utility function to convert HSV color values to RGB, used for dynamic coloring of the tesseract's edges.
    *   `connect_points(p1, p2, proj_points, offset)`: Draws a line between two projected 2D points, applying the current dynamic color.
    *   `draw_edges(proj_points)`: Defines which projected points should be connected to form the edges of the tesseract, effectively drawing two interconnected 3D cubes.
    *   **Animation Loop:** The main loop continuously updates rotation angles and `hue` (for color cycling), clears the screen, re-projects and draws the tesseract, and handles Pygame events.

### `Donut.py`

This script renders an animated, spinning 3D torus (donut) as ASCII art directly in a Pygame window, featuring depth buffering and dynamic coloring.

*   **Purpose:** To visually demonstrate 3D rendering concepts like perspective projection, Z-buffering (for depth perception), and luminance calculation, all rendered using ASCII characters.
*   **Methods & Logic:**
    *   **Torus Parameters:** `R1` (radius of the torus tube) and `R2` (distance from the center of the tube to the center of the torus).
    *   **Projection Constants:** `K1` and `K2` are scaling factors for projection.
    *   `theta_spacing` & `phi_spacing`: Control the density of points sampled on the torus surface.
    *   `chars`: A string of characters ordered by increasing perceived "darkness" or density, used to represent different luminance levels.
    *   `hsv2rgb(h, s, v)`: Converts HSV color values to RGB for dynamic coloring of the ASCII characters.
    *   `text_display(char, x, y)`: Renders a single character at specified screen coordinates with a color derived from `hue`.
    *   **Rendering Loop:**
        *   Initializes `output` (a 1D array to store characters for each screen pixel) and `zbuffer` (a 1D array to store depth values for each screen pixel).
        *   Iterates through `theta` (angle around the torus tube) and `phi` (angle around the torus's axis of revolution) to sample points on the torus surface.
        *   Calculates the 3D (x, y, z) coordinates of each point after applying rotations `A` and `B`.
        *   Performs perspective projection to 2D screen coordinates (`xp`, `yp`).
        *   Calculates `ooz` (one over z), which is proportional to the distance from the viewer.
        *   **Z-buffering:** If the current point's `ooz` is greater than the value in `zbuffer[position]` (meaning it's closer to the viewer), its `ooz` is stored, and its `luminance (L)` is calculated.
        *   **Luminance Mapping:** `L` is mapped to an index into the `chars` string to select the appropriate ASCII character for that pixel.
        *   After processing all points, the `output` array is iterated, and `text_display` draws each character on the Pygame screen.
        *   **Animation:** `A` and `B` angles are incremented for continuous rotation, and `hue` is updated for color cycling.
        *   **User Input:** Handles Pygame events for quitting, pausing (spacebar), changing `hue` (c), adjusting `K2` (up/down arrows), and `pixel_width`/`pixel_height` (left/right arrows).

## Requirements

Ensure you have Python 3.x installed.
The projects require the following Python libraries:

*   `numpy`: For numerical operations and matrix manipulation (linear algebra).
*   `pygame`: For creating graphical interfaces and animations.
*   `tkinter`: (Usually bundled with Python) For the GUI in `Linear_Project.py`.
*   `colorsys`: (Built-in Python module) For HSV to RGB color conversions.

## Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/Hazem-74/Linear-Alg-Donut.git
    cd Linear-Alg-Donut
    ```

2.  **Install dependencies:**
    It's recommended to use a virtual environment.
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    pip install numpy pygame
    ```

## How to Run

After cloning the repository and installing dependencies, you can run each project individually:

*   **To run the Hill Cipher GUI:**
    ```bash
    python Linear_Project.py
    ```

*   **To run the Tesseract (4D Cube) visualization:**
    ```bash
    python tesseract.py
    ```

*   **To run the Spinning Donut ASCII art animation:**
    ```bash
    python Donut.py
    ```

## Usage Examples

### Hill Cipher (`Linear_Project.py`)

1.  Run the script. A window will appear.
2.  Enter your plaintext (e.g., `HELLO WORLD`) into the "Plaintext:" field.
3.  Enter your key matrix as a Python list of lists (e.g., `[[6, 24], [13, 16]]`) into the "Key:" field.
4.  Click "Encrypt". The ciphertext will be displayed in a message box.
5.  To decrypt, enter the ciphertext into the "Ciphertext:" field and the same key. Click "Decrypt".

### Tesseract (`tesseract.py`)

1.  Run the script. A window will open showing a spinning 4D hypercube.
2.  The tesseract will continuously rotate, and its color will cycle.
3.  Press `ESC` to quit the application.

### Spinning Donut (`Donut.py`)

1.  Run the script. A window will open displaying a spinning ASCII art donut.
2.  The donut will continuously rotate, and its character colors will cycle.
3.  **Controls:**
    *   `SPACE`: Pause/unpause the animation.
    *   `ESC`: Quit the application.
    *   `C`: Advance the color cycle.
    *   `UP` / `DOWN` arrows: Adjust the `K2` projection constant (changes perceived depth/size).
    *   `LEFT` / `RIGHT` arrows: Adjust the `pixel_width` and `pixel_height` (changes character density/resolution).

## Contributing

Contributions are welcome! If you have suggestions for improvements or new features, please feel free to open an issue or submit a pull request.

## License

This project is open-source and available under the [MIT License](LICENSE).
(Note: A `LICENSE` file would need to be created in the repository).