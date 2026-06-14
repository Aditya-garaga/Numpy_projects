#MATRIX CALUCULATOR
#1.MATRIX ADDITION ELEMENT WISE,2.MATRIX SUBTRACTION ELEMENT WISE,3.MATRIX MULTIPICATION ELEMENT WISE,4.MATRIX DIVISION ELEMENT WISE
#5.MATRIX MULTIPLICATION ,6.MATRIX TRANSPOSE,7.MATRIX DETERMINANT,8.MATRIX INVERSE


import numpy as np


#Functions:
def addition(a,b):  #1.MATRIX ADDITION ELEMENT WISE
  return a+b
def subtraction(a,b): #2.MATRIX SUBTRACTION ELEMENT WISE
  return a-b
def multiplication(a,b): #3.MATRIX MULTIPICATION ELEMENT WISE
  return a*b
def divison(a,b): #4.MATRIX DIVISION ELEMENT WISE
  return a/b
def matrix_multiplication(a,b): #5.MATRIX MULTIPLICATION
  return np.dot(a,b)
def matrix_transpose(a,b): #6.MATRIX TRANSPOSE
  return np.transpose(a),np.transpose(b)
def matrix_determinant(a,b): #7.MATRIX DETERMINANT
  return np.linalg.det(a),np.linalg.det(b)
def matrix_inverse(a,b):  #8.MATRIX INVERSE
  return np.linalg.inv(a),np.linalg.inv(b)


#user input
rows=int(input("Enter number of rows :")) #how many rows
columns=int(input("enter number of colums : ")) #how many columns
print("-"*100)


elements=rows*columns #loop iteration

#first list
list_a=[] #empty list

#first loop
element_1=1
for _ in range(elements): #loop
  values_1=int(input(f"enter values for first array,element{element_1}:"))
  list_a.append(values_1)
  element_1+=1

#converting list into array
#first array
array1=np.array(list_a)
#reshaping according to the rows and colums
reshaping1=array1.reshape(rows,columns)


print("-"*100)
#second list
list_b=[] #empty list

#second loop
element_2=1
for _ in range(elements):#loop
  values_2=int(input(f"enter values for second array,element{element_2} :"))
  list_b.append(values_2)

#converting list into array
#second array
array2=np.array(list_b)
#reshaping according to the rows and colums
reshaping2=array2.reshape(rows,columns)

print("-"*100)

print("first array: \n",reshaping1)
print("second array: \n",reshaping2)

print("-"*100)
print("CHOOSE YOUR OPTION TO PERFORM THE TASK :\n1.MATRIX ADDITION ELEMENT WISE\n2.MATRIX SUBTRACTION ELEMENT WISE\n3.MATRIX MULTIPICATION ELEMENT WISE\n4.MATRIX DIVISION ELEMENT WISE\n5.MATRIX MULTIPLICATION \n6.MATRIX TRANSPOSE\n7.MATRIX DETERMINANT\n8.MATRIX INVERSE")
print("-"*100)

while True:
  try:
    option=int(input("enter the value in between 1 and 8 :"))
    if option==1:
      print("addition of two matrix values\n:",addition(reshaping1,reshaping2))

    elif option==2:
      print("subtraction of two matrix values\n:",subtraction(reshaping1,reshaping2))

    elif option==3:
      print("multiplication of two matrix values\n:",multiplication(reshaping1,reshaping2))

    elif option==4:
      print("division of two matrix values\n:",divison(reshaping1,reshaping2))

    elif option==5:
      print(matrix_multiplication(reshaping1,reshaping2))

    elif option==6:
       print(matrix_transpose(reshaping1,reshaping2))

    elif option==7:
      if rows == columns:
        print(matrix_determinant(reshaping1,reshaping2))
      else:
        print("not a square matrix")

    elif option==8:
      if rows == columns :
        determinate1=np.linalg.det(reshaping1)
        determinate2=np.linalg.det(reshaping2)
        if determinate1 and determinate2 != 0:
           print(matrix_inverse(reshaping1,reshaping2))
        else:
          print("det  equal to zero")
      else:
        print("not a square matrix")

    else:
      print("wrong number ")

  except:
    print("given input wrong")

  user=input("Are you want to do another operation [yes/no] :")
  if user.lower()=='yes':
     print("one more operation")
  elif user.lower()=="no":
    break
  else:
    print("wrong input")
    break











