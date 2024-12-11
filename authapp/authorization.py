from rest_framework import authentication

class TokenToBearerAuthentication(authentication.TokenAuthentication):
    """
    Overrides TokenAuthentication class to change 'Token' keyword to 'Bearer'
    """
    keyword = 'Bearer'
