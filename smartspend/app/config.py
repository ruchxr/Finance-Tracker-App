from datetime import timedelta
import os

class Config:
    SECRET_KEY = 'thisisasupersecretkey'
    SQLALCHEMY_DATABASE_URI = 'postgresql://postgres:Ruchir%4015092002@localhost:5432/smartspend'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET_KEY = 'jwt-secret-key'
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(minutes = 3600)
    JWT_TOKEN_LOCATION = ["cookies"]
    JWT_ACCESS_COOKIE_NAME = "access_token_cookie"
    JWT_REFRESH_COOKIE_NAME = "refresh_token_cookie"
    
    JWT_COOKIE_SECURE = False
    JWT_COOKIE_CSRF_PROTECT = False

class DevelopmentConfig(Config):
    DEBUG = True

class ProductionConfig(Config):
    DEBUG = False
    