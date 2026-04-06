class Validador:
    def __init__(self, word: str, base:str | int = 'bin'):
        self.word = word
        self.base = str(base)
    
    def comprobar_longitud(self):
        if self.base == 'hex':
            return len(self.word.removeprefix('0x')) == 8 # longitud de la palabra en hexadecimal -> 8 caracteres
    
        if self.base == 'bin':
            return len(self.word) == 32 # longitud de la palabra en binario -> 32 bits
    
    def validar(self):
        if self.base not in ('hex', 'bin'):
            raise ValueError('Base no válida')
        
        if not self.comprobar_longitud():
            raise ValueError('Longitud de palabra de instruccion incorrecta')
        