from db.database import db

calls = {}


def save_call(token, mc):

    calls[token] = mc


def get_calls():

    return calls