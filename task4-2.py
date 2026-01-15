from PIL import Image
import os

def encrypt_decrypt_image(image_path, key):
    """
    Encrypts or decrypts an image using a simple XOR operation on each pixel.
    The same function is used for both operations.
    """
    try:
        # Open the image
        with Image.open(image_path) as img:
            # Convert to a byte array
            img_byte_array = bytearray(img.tobytes())
            
            # Apply XOR operation to each byte
            for i in range(len(img_byte_array)):
                img_byte_array[i] ^= key
            
            # Create a new image from the modified byte array
            # Need to specify the correct mode and size to reconstruct the image
            modified_img = Image.frombytes(img.mode, img.size, img_byte_array)
            return modified_img
            
    except IOError as e:
        print(f"Error processing image: {e}")
        return None

def main():
    print("--- Simple Image Encryption Tool ---")
    
    # Get image path from user
    image_path = input("Enter the path to the image file: ")
    if not os.path.exists(image_path):
        print("File not found!")
        return

    # Get an integer key from user
    try:
        key = int(input("Enter an integer key for encryption/decryption (e.g., 123): "))
    except ValueError:
        print("Invalid key. Please enter an integer.")
        return

    # Encrypt the image
    encrypted_image = encrypt_decrypt_image(image_path, key)
    if encrypted_image:
        encrypted_path = "encrypted_image.png"
        encrypted_image.save(encrypted_path)
        print(f"Image encrypted successfully and saved as '{encrypted_path}'")
        print("\nNote: The encrypted image file will appear corrupted or unreadable.")

        # Optional: Decrypt the image back
        decrypt_choice = input("Do you want to decrypt the image now? (yes/no): ").lower()
        if decrypt_choice == 'yes':
            decrypted_image = encrypt_decrypt_image(encrypted_path, key)
            if decrypted_image:
                decrypted_path = "decrypted_image_original.png"
                decrypted_image.save(decrypted_path)
                print(f"Image decrypted successfully and saved as '{decrypted_path}'")
                print("The decrypted image should match your original image.")

if __name__ == "__main__":
    main()