from fastapi import FastAPI
from model import product

app = FastAPI()

@app.get('/')
def jai():
    return 'shree ram'

products=[product(1,"phone"),
          product(2,"laptop"),
          ]
@app.get('/products')
def all_product():
    return products  