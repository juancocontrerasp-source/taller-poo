"""
Módulo de servicios para Museo - Servicio de Autenticación
"""

from modelos.usuario import Usuario


class ServicioAutenticacion:
    """
    Clase para manejar la autenticación de usuarios.
    Aplica encapsulamiento.
    """
    def __init__(self):
        self._usuarios = {}

    def registrar_usuario(self, usuario: Usuario):
        self._usuarios[usuario.email] = usuario

    def autenticar(self, email: str, contrasena: str) -> Usuario:
        if email in self._usuarios:
            usuario = self._usuarios[email]
            if usuario.contrasena == contrasena:
                return usuario
        raise ValueError("Credenciales inválidas")