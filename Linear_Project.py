import numpy as np
import tkinter as tk
from tkinter import messagebox
from functools import partial


# Function to convert a string into a matrix of numbers
def string_to_matrix(text, n):
    text = text.upper().replace(" ", "")
    matrix = []
    row = []
    for char in text:
        row.append(ord(char) - 65)  # Convert character to ASCII value (A=0, B=1, ...)
        if len(row) == n:
            matrix.append(row)
            row = []
    if row:
        while len(row) < n:
            row.append(0)  # Pad with zeros if necessary
        matrix.append(row)
    return matrix

# Function to convert a matrix of numbers into a string
def matrix_to_string(matrix):
    text = ""
    for row in matrix:
        for num in row:
            text += chr(num + 65)
            # Convert number to character (0=A, 1=B, ...)
    return text
# Function to calculate the modular inverse of a matrix
def mod_inverse(matrix, modulus):
    det = int(np.round(np.linalg.det(matrix))) % modulus
    det_inv = -1
    for i in range(modulus):
        if (det * i) % modulus == 1:
            det_inv = i
            break
    if det_inv == -1:
        raise ValueError("Matrix is not invertible modulo 26")
    adj_matrix = np.round(det_inv * np.linalg.inv(matrix)).astype(int) % modulus
    inv_matrix = (det_inv * det * adj_matrix) % modulus
    return inv_matrix

# Function to decrypt a ciphertext using the Hill cipher algorithm
def hill_cipher_decrypt(ciphertext, key):
    n = len(key)
    ciphertext_matrix = string_to_matrix(ciphertext, n)
    key_matrix = np.array(key)
    try:
        key_inverse = mod_inverse(key_matrix, 26)
        plaintext_matrix = np.dot(ciphertext_matrix, key_inverse) % 26
        plaintext = matrix_to_string(plaintext_matrix)
        return plaintext
    except ValueError as e:
        print(str(e))
        return None
# Function to encrypt a plaintext using the Hill cipher algorithm
def hill_cipher_encrypt(plaintext, key):
    n = len(key)
    plaintext_matrix = string_to_matrix(plaintext, n)
    key_matrix = np.array(key)
    ciphertext_matrix = np.dot(plaintext_matrix, key_matrix) % 26
    ciphertext = matrix_to_string(ciphertext_matrix)
    return ciphertext

# Example usage
plaintext = "HELLO WORLD"
key = [[6, 24], [13, 16]]  # 2x2 key matrix
ciphertext = hill_cipher_encrypt(plaintext, key)
decrypted_text = hill_cipher_decrypt(ciphertext, key)

print("Plaintext:", plaintext)
print("Ciphertext:", ciphertext)
print("Decrypted text:", decrypted_text)

# Import the Hill cipher functions from the previous code
# (string_to_matrix, matrix_to_string, mod_inverse, hill_cipher_encrypt, hill_cipher_decrypt)

# Function to handle the encryption process
def encrypt_text(plaintext_entry, key_entry):
    plaintext = plaintext_entry.get()
    key = key_entry.get()
    try:
        key_matrix = eval(key)
        ciphertext = hill_cipher_encrypt(plaintext, key_matrix)
        messagebox.showinfo("Encryption Result", f"Ciphertext: {ciphertext}")
    except:
        messagebox.showerror("Error", "Invalid key format!")

# Function to handle the decryption process
def decrypt_text(ciphertext_entry, key_entry):
    ciphertext = ciphertext_entry.get()
    key = key_entry.get()
    try:
        key_matrix = eval(key)
        plaintext = hill_cipher_decrypt(ciphertext, key_matrix)
        messagebox.showinfo("Decryption Result", f"Plaintext: {plaintext}")
    except:
        messagebox.showerror("Error", "Invalid key format!")

# Create the GUI window
window = tk.Tk()
window.title("Hill Cipher GUI")
window.geometry("500x300")  # Set the window size
# Create labels and entry fields for plaintext, ciphertext, and key
plaintext_label = tk.Label(window, text="Plaintext:")
plaintext_label.pack()
plaintext_entry = tk.Entry(window)
plaintext_entry.pack()

ciphertext_label = tk.Label(window, text="Ciphertext:")
ciphertext_label.pack()
ciphertext_entry = tk.Entry(window)
ciphertext_entry.pack()

key_label = tk.Label(window, text="Key:")
key_label.pack()
key_entry = tk.Entry(window)
key_entry.pack()

# Create buttons for encryption and decryption
encrypt_button = tk.Button(window, text="Encrypt", command=partial(encrypt_text, plaintext_entry, key_entry))
encrypt_button.pack()

decrypt_button = tk.Button(window, text="Decrypt", command=partial(decrypt_text, ciphertext_entry, key_entry))
decrypt_button.pack()

# Run the GUI
window.mainloop()
