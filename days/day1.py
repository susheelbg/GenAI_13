# learn how to define a function
def decorater_1(table):
   def wrapper(num):
      print(f"this is table {num}")
      table(num)
      print("the end")
   return wrapper
@decorater_1 
def table(num):
 for i in range(1,11):
     print(f'{num}X{i}={num*i}')
   

table(2)   

#list comprision 
names = ["ai","susheel","you"]
upper=[i.upper() for i in names]
print(upper)

num=[2,3,4,5,6]
square=[i*i for i in num]
print(square)

#dict comprision 
products = ["Laptop", "Mouse", "Monitor", "Keyboard"]
prices = [50000, 1500, 12000, 3500]

fil_dict={i:n for i,n in zip(products,prices)}
print(fil_dict)

model_scores = {
    "Natural Language": 0.95,
    "Image Recognition": 0.72,
    "Data Pipelines": 0.88,
    "Legacy Systems": 0.45,
    "Neural Networks": 0.91
}

high_value={i:n for i,n in model_scores.items() if n>0.8}
print(high_value) 