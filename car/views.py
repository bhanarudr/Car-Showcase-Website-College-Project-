from django.shortcuts import render,redirect
import mysql.connector as sql
# Create your views here.

def home(request):
  return render(request,'car/home.html')

def register(request):
  if request.method == 'POST':
    user=request.POST['usrname']
    email=request.POST['email']
    password=request.POST['pass']
    phone=request.POST['phone']
    con=sql.connect(
      host='localhost',
      user='root',
      password='master',
      database='mycar'
    )
    
    cursor = con.cursor()
    
    query="""insert into registration(user,email,password,phone)values('{}','{}','{}','{}')""".format(user,email,password,phone)
    cursor.execute(query)
    con.commit()
    query1="""insert into login(email,password,phone)values('{}','{}','{}')""".format(email,password,phone)
    cursor.execute(query1)
    
    con.commit()
    cursor.close()
    con.close()
    return redirect('succr')
  else:
    return render(request,'car/registration.html')

def login(request):
  if request.method == 'POST':
    email=request.POST['email']
    password=request.POST['pass']
    phone=request.POST['phone']
    con=sql.connect(
      host='localhost',
      user='root',
      password='master',
      database='mycar'
    )
    
    cursor = con.cursor()
    query = """select * from login where email='{}' and password='{}' and phone='{}' """.format(email,password,phone)
    cursor.execute(query)
    records=cursor.fetchall()
    if records:
      return redirect('succl')
    else:
      return render(request,'car/login.html',{'status':'Please register first before login you will be redirected to registration page after clicking on registration'})
  else:
    return render(request,'car/login.html')

def model(request):
  return render(request,'car/model.html')

def contact(request):
  return render(request,'car/contact.html')

def aboutus(request):
  return render(request,'car/aboutus.html')

def succ_log(request):
  return render(request,'car/succ-login.html')

def succ_reg(request):
  return render(request,'car/succ-reg.html')

def car_succ(request):
  return render (request,'car/car-reg-succ.html')