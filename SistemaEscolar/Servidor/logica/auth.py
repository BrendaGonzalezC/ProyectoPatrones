class Auth:

    usuario = "admin"
    password = "1234"

    @staticmethod
    def login(user, pwd):
        return user == Auth.usuario and pwd == Auth.password