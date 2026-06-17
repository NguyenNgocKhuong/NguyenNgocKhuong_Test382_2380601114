import sys
import os
from PyQt5 import QtWidgets, QtCore
from cipher.ui.rsa import Ui_MainWindow
from cipher.rsa.rsa_cipher import RSACipher
import base64

class RSAMainApp(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.rsa_cipher = RSACipher()

        # Connect buttons
        self.ui.btn_gen_keys.clicked.connect(self.generate_keys)
        self.ui.btn_encrypt.clicked.connect(self.encrypt_message)
        self.ui.btn_decrypt.clicked.connect(self.decrypt_message)
        self.ui.btn_sign.clicked.connect(self.sign_message)
        self.ui.btn_verify.clicked.connect(self.verify_message)

    def generate_keys(self):
        try:
            self.rsa_cipher.generate_keys()
            self.ui.txt_info.setPlainText("Keys generated successfully in cipher/rsa/keys/")
        except Exception as e:
            self.ui.txt_info.setPlainText(f"Error generating keys: {str(e)}")

    def encrypt_message(self):
        try:
            _, public_key = self.rsa_cipher.load_keys()
            plain_text = self.ui.txt_plain_text.toPlainText()
            if not plain_text:
                self.ui.txt_info.setPlainText("Please enter text to encrypt.")
                return
            cipher_bytes = self.rsa_cipher.encrypt(plain_text, public_key)
            cipher_hex = cipher_bytes.hex()
            self.ui.txt_cipher_text.setPlainText(cipher_hex)
            self.ui.txt_info.setPlainText("Encryption successful.")
        except Exception as e:
            self.ui.txt_info.setPlainText(f"Error encrypting: {str(e)}")

    def decrypt_message(self):
        try:
            private_key, _ = self.rsa_cipher.load_keys()
            cipher_hex = self.ui.txt_cipher_text.toPlainText().strip()
            if not cipher_hex:
                self.ui.txt_info.setPlainText("Please enter cipher text to decrypt.")
                return
            cipher_bytes = bytes.fromhex(cipher_hex)
            plain_text = self.rsa_cipher.decrypt(cipher_bytes, private_key)
            if plain_text is False:
                self.ui.txt_info.setPlainText("Decryption failed (Wrong key or corrupted data).")
            else:
                self.ui.txt_plain_text.setPlainText(plain_text)
                self.ui.txt_info.setPlainText("Decryption successful.")
        except Exception as e:
            self.ui.txt_info.setPlainText(f"Error decrypting: {str(e)}")

    def sign_message(self):
        try:
            private_key, _ = self.rsa_cipher.load_keys()
            plain_text = self.ui.txt_plain_text.toPlainText()
            if not plain_text:
                self.ui.txt_info.setPlainText("Please enter text to sign.")
                return
            signature = self.rsa_cipher.sign(plain_text, private_key)
            self.ui.txt_sign.setPlainText(signature.hex())
            self.ui.txt_info.setPlainText("Signature successful.")
        except Exception as e:
            self.ui.txt_info.setPlainText(f"Error signing: {str(e)}")

    def verify_message(self):
        try:
            _, public_key = self.rsa_cipher.load_keys()
            plain_text = self.ui.txt_plain_text.toPlainText()
            signature_hex = self.ui.txt_sign.toPlainText().strip()
            if not plain_text or not signature_hex:
                self.ui.txt_info.setPlainText("Please enter plain text and signature to verify.")
                return
            signature = bytes.fromhex(signature_hex)
            is_valid = self.rsa_cipher.verify(plain_text, signature, public_key)
            if is_valid:
                self.ui.txt_info.setPlainText("Verification Successful: Signature matches!")
            else:
                self.ui.txt_info.setPlainText("Verification Failed: Invalid signature!")
        except Exception as e:
            self.ui.txt_info.setPlainText(f"Error verifying: {str(e)}")


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = RSAMainApp()
    window.show()
    sys.exit(app.exec_())
