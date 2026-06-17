class PlayfairCipher:
    def __init__(self):
        pass

    def create_matrix(self, key: str) -> list:
        
        key = key.upper().replace('J', 'I')
        matrix = []
        seen = set()
        
        
        for char in key:
            if char.isalpha() and char not in seen:
                seen.add(char)
                matrix.append(char)
                
        
        alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
        for char in alphabet:
            if char not in seen:
                seen.add(char)
                matrix.append(char)
                
        
        matrix_2d = [[None] * 5 for _ in range(5)]
        for r in range(5):
            for c in range(5):
                matrix_2d[r][c] = matrix[r * 5 + c]
                
        return matrix_2d

    def _find_position(self, matrix: list, char: str):
        for r in range(5):
            for c in range(5):
                if matrix[r][c] == char:
                    return r, c
        return None

    def split_pair(self, text: str) -> list:
        text = text.upper().replace('J', 'I')
        cleaned = [char for char in text if char.isalpha()]
        
        prepared = []
        i = 0
        while i < len(cleaned):
            char1 = cleaned[i]
            if i + 1 < len(cleaned):
                char2 = cleaned[i+1]
                if char1 == char2:
                    prepared.append((char1, 'X'))
                    i += 1
                else:
                    prepared.append((char1, char2))
                    i += 2
            else:
                prepared.append((char1, 'X'))
                i += 1
                
        return prepared

    def playfair_encrypt(self, plain_text: str, key: str) -> str:
        matrix = self.create_matrix(key)
        
        pairs = self.split_pair(plain_text)
        cipher_text = []
        
        for char1, char2 in pairs:
            r1, c1 = self._find_position(matrix, char1)
            r2, c2 = self._find_position(matrix, char2)
            
            if r1 == r2: 
                cipher_text.append(matrix[r1][(c1 + 1) % 5])
                cipher_text.append(matrix[r2][(c2 + 1) % 5])
            elif c1 == c2: 
                cipher_text.append(matrix[(r1 + 1) % 5][c1])
                cipher_text.append(matrix[(r2 + 1) % 5][c2])
            else: 
                cipher_text.append(matrix[r1][c2])
                cipher_text.append(matrix[r2][c1])
                
        return "".join(cipher_text)

    def playfair_decrypt(self, cipher_text: str, key: str) -> str:
        matrix = self.create_matrix(key)
        cipher_text = cipher_text.upper().replace('J', 'I')
        plain_text = []
        
        for i in range(0, len(cipher_text), 2):
            if i + 1 >= len(cipher_text): break
            char1, char2 = cipher_text[i], cipher_text[i+1]
            r1, c1 = self._find_position(matrix, char1)
            r2, c2 = self._find_position(matrix, char2)
            
            if r1 == r2: 
                plain_text.append(matrix[r1][(c1 - 1 + 5) % 5])
                plain_text.append(matrix[r2][(c2 - 1 + 5) % 5])
            elif c1 == c2: 
                plain_text.append(matrix[(r1 - 1 + 5) % 5][c1])
                plain_text.append(matrix[(r2 - 1 + 5) % 5][c2])
            else: 
                plain_text.append(matrix[r1][c2])
                plain_text.append(matrix[r2][c1])
                
        return "".join(plain_text)