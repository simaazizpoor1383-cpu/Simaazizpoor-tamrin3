#  متد های لیست
# append() :کار با متد 
# افزدن یک لیست به لیست مورد نظر 
a=["apple","banana","chery"]
b=["ford","bmw","volvo"]
a.append(b)
print(a)
# افزودن یک عنصر به لیست مورد نظر
fruits=['apple','banana','chery']
fruits.append("orange")
print(fruits)
print("---------------------------------------------------------------------------------------------")
#  clear() :کار با متد 
fruits2=['apple', 'banana', 'chery', 'orange']
fruits2.clear()
print(fruits2)
print("---------------------------------------------------------------------------------------------")
#  copy() :کار با متد 
fruits3=['apple', 'banana', 'chery', 'orange']
x=fruits3.copy()
print(x)
print("---------------------------------------------------------------------------------------------")
#  count() :کار با متد 
points=[1,4,2,9,7,8,9,3,1]
x1=points.count(9)
print(x1)
# مثال 2
fruits4=['apple','banana','chery']
x2=fruits4.count('chery')
print(x2)
print("---------------------------------------------------------------------------------------------")
#  extend() :کار با متد 
fruits5=['apple','banana','chery']
cars=["ford","bmw","volvo"]
fruits5.extend(cars)
print(fruits5)
print("---------------------------------------------------------------------------------------------")
#  index() :کار با متد 
fruits6=['apple','banana','cherry','kiwi','mango','orange','cherry']
x3=fruits6.index("cherry",4)
print(x3)
# مثال دو
fruits7=['apple','banana','cherry']
x4=fruits7.index("cherry")
print(x4)
print("---------------------------------------------------------------------------------------------")
#   insert() :کار با متد 
fruits8=['apple','banana','cherry']
fruits8.insert(1,"orange")
print(fruits8)
print("---------------------------------------------------------------------------------------------")
#  pop() :کار با متد 
fruits9=['apple','banana','cherry']
fruits9.pop(1)
print(fruits9)
# مثال دو
my_list=[10,20,30]
x=my_list.pop()
print(my_list)
print(x)
# مثال سوم
fruits10=['apple','banana','cherry']
f=fruits10.pop(1)
print(fruits10)
print("---------------------------------------------------------------------------------------------")
#  rimove() :کار با متد 
fruits11=['apple','banana','cherry','banana']
fruits11.remove("banana")
print(fruits11)
print("---------------------------------------------------------------------------------------------")
#  del() :کار با متد 
my_list1=[1,2,3]
del my_list1[1]
print(my_list1)
print("---------------------------------------------------------------------------------------------")
#  reverse() :کار با متد 
fruits12=['apple','banana','cherry']
fruits12.reverse()
print(fruits12)
print("---------------------------------------------------------------------------------------------")
#  sort() :کار با متد 
cars1=["ford","bmw","volvo"]
cars1.sort()
print(cars1)
print("---------------------------------------------------------------------------------------------")
# بررسی دیتا تایپ تاپل
thistuple=('apple','banana','cherry')
print(thistuple)
print("---------------------------------------------------------------------------------------------")
#   tuple():یعنی تابع [constructor] کار با تابع 
my_list2=[1,2,3]
my_tuple=tuple(my_list2)
print(my_tuple)
print("---------------------------------------------------------------------------------------------")
# بررسی دسترسی به ایتم های تاپل
thistuple1=('apple','banana','cherry')
print(thistuple1[1])
print(thistuple1[-1])
print("---------------------------------------------------------------------------------------------")
# اندیس گذاری به صورت محدوده ای
thistuple2=('apple','banana','cherry','orange','kiwi','melon','mango')
print(thistuple2[2:5])
print(thistuple2[:4])
print(thistuple2[-4:-1])
print("---------------------------------------------------------------------------------------------")
# in برسی موجودیت یک ایتم در تاپل با استفاده از کلمه کلیدی
thistuple3=('apple','banana','cherry')
if "apple" in thistuple3:
    print("yes 'apple' is in fruits tuple")
    print("---------------------------------------------------------------------------------------------")
# بروز رسانی تاپل ها
x5=('apple','banana','cherry')
y=list(x5)
y[1]="kiwi"
x5=tuple(y)
print(x5)
# مثال دو
thistuple4=('apple','banana','cherry')
y1=list(thistuple4)
y1.append("orange")
thistuple4=tuple(y1)
print(thistuple4)
# مثال سوم
thistuple5=('apple','banana','cherry')
y2=("orange",)
thistuple5+=y2
print(thistuple5)
# مثال چهارم
thistuple6=('apple','banana','cherry')
y3=list(thistuple6)
y3.remove("apple")
thistuple6=tuple(y3)
print(thistuple6)
# مثال پنجم
# thistuple7=('apple','banana','cherry')
# del thistuple7
# print(thistuple7)
print("---------------------------------------------------------------------------------------------")
# کردن در تاپل هاunpack 
fruits13=('apple','banana','cherry')
(green,yellow,red)=fruits13
print(green)
print(yellow)
print(red)
#  کردنunpackنوع دیگری از 
fruits14=('apple','banana','cherry','strawberry','raspberry')
(green,yellow,*red)=fruits14
print(green)
print(yellow)
print(red)
# مثال دوم
fruits15=('apple','banana','cherry','strawberry','raspberry')
(green,*tropic,red)=fruits15
print(green)
print(tropic)
print(red)
print("---------------------------------------------------------------------------------------------")
# تاپل های حلقه 
thistuple7=('apple','banana','cherry')
for x in thistuple7:
    print(x)
# مثال دوم
thistuple8=('apple','banana','cherry')
i=0
while i<len(thistuple8):
 print(thistuple8[i])
 i=i+1
 print("---------------------------------------------------------------------------------------------")
# اتصال تاپل ها
tuple1=("a","b","c")
tuple2=(1,2,3)
tuple3=tuple1+tuple2
print(tuple3)
# مثال دوم {ضرب تاپل ها}
fruits16=('apple','banana','cherry')
mytuple=fruits16*2
print(mytuple)
print("---------------------------------------------------------------------------------------------")
# متد های تاپل
# count() :کار با متد
itistuple=(1,3,7,8,7,5,4,6,8,5)
zx=itistuple.count(8)
print(zx)
#  index() :کار با متد
itistuple1=(1,3,7,8,7,5,4,6,8,5)
zx1=itistuple1.index(8)
print(zx1)
print("---------------------------------------------------------------------------------------------")
# کار با مجموعه ها
thisset=set(('apple','banana','cherry'))
print(thisset)
# setتعیین تایپ یا نوع متغییر با دستور 
thisset1={'limon','elma','karpuz'}
print(type(thisset1))
print("---------------------------------------------------------------------------------------------")
# دسترسی به ایتم های مجموعه
thisset2={'limon','elma','karpuz'}
for x in thisset2:
   print(x)
   print("---------------------------------------------------------------------------------------------")
#   کار با متد های مجموعه
# add() :بررسی متد 
set1={'limon','elma','karpuz'}
set1.add('portacal')
print(set1)
print("---------------------------------------------------------------------------------------------")
# update() :بررسی متد 
set2={'karpuz', 'limon', 'elma', 'portacal'}
list1=['kivi','kavun']
set2.update(list1)
print(set2)
# مثال دوم
set3={'karpuz', 'limon', 'elma', 'portacal'}
set4={'google','microsoft','elma'}
set5=set3.intersection(set4)
print(set5)
print("---------------------------------------------------------------------------------------------")
# frozenset() :بررسی متد 
my_list3=['karpuz', 'limon', 'elma', 'portacal']
a=frozenset(my_list3)
print(a)
# مثال دوم
# my_list4=['karpuz', 'limon', 'elma', 'portacal']
# a1=frozenset(my_list4)
# a1[1]="strawberry" فریز شده است پس در نتیجه تغییرات فعلی بر روی این متغییر اعمال نشده ودر صورت اجرای کد با خطا مواجه می شویمfrozensetبه علت اینکه متغییر فعلی با استفاده از تابع 
print("---------------------------------------------------------------------------------------------")
# کار با دیکشنری ها در
thisdict={
"brand":"ford",
"model":"mustang",
"year":"1964"}
print(thisdict)
# مثال دوم
thisdict1={
"brand":"ford",
"model":"mustang",
"year":"1964"}
print(thisdict1['brand'])
print("---------------------------------------------------------------------------------------------")
dict1=dict(name="sima",age=20,country="iran")
print(dict1)
print("---------------------------------------------------------------------------------------------")
# دسترسی به ایتم های موجود در دیکشنری
# روش اول:
thisdict2={
"brand":"ford",
"model":"mustang",
"year":"1964"}
zx=(thisdict2['brand'])
print(zx)
# روش دوم:
thisdict3={
"brand":"ford",
"model":"mustang",
"year":"1964"}
zx=(thisdict3.get("model"))
print(zx)
print("---------------------------------------------------------------------------------------------")
# keys()بررسی متد 
thisdict4={
"brand":"ford",
"model":"mustang",
"year":"1964"}
zx=(thisdict4.keys())
print(zx)
print("---------------------------------------------------------------------------------------------")
# value()بررسی متد 
thisdict5={
"brand":"ford",
"model":"mustang",
"year":"1964"}
zx=(thisdict5.values())
print(zx)
print("---------------------------------------------------------------------------------------------")
# items()بررسی متد 
thisdict6={
"brand":"ford",
"model":"mustang",
"year":"1964"}
zx=(thisdict6.items())
print(zx)
print("---------------------------------------------------------------------------------------------")
# update()بررسی متد 
thisdict8={
"brand":"ford",
"model":"mustang",
"year":"1964"}
thisdict8.update({'year':"2013"})
print(thisdict8)
print("---------------------------------------------------------------------------------------------")
# inبررسی موجودیت یک ایتم در دیکشنری با کلمه کلیدی
thisdict7={
"brand":"ford",
"model":"mustang",
"year":"1964"}
if "model"in thisdict7:
  print("yes")
  print("---------------------------------------------------------------------------------------------")
# افزودن ایتم جدید به دیکشنری
thisdict9={
"brand":"ford",
"model":"mustang",
"year":"1964"}
thisdict9["color"]="green"
print(thisdict9)
print("---------------------------------------------------------------------------------------------")
# حذف ایتم از دیکشنری با متد های مختلف
# pop()بررسی متد 
thisdict10={
"brand":"ford",
"model":"mustang",
"year":"1964"}
thisdict10.pop("model")
print(thisdict10)
print("---------------------------------------------------------------------------------------------")
# popitem()بررسی متد 
thisdict11={
"brand":"ford",
"model":"mustang",
"year":"1964"}
thisdict11.popitem()
print(thisdict11)
print("---------------------------------------------------------------------------------------------")
# del()بررسی متد 
thisdict12={
"brand":"ford",
"model":"mustang",
"year":"1964"}
del thisdict12["brand"]
print(thisdict12)
print("---------------------------------------------------------------------------------------------")
# clear()بررسی متد 
thisdict13={
"brand":"ford",
"model":"mustang",
"year":"1964"}
thisdict13.clear()
print(thisdict13)
print("---------------------------------------------------------------------------------------------")
# پیمایش در دیکشنری
thisdict14={
"brand":"ford",
"model":"mustang",
"year":"1964"}
for x in thisdict14 :
   print(thisdict14[x])
#  نوع دوم از پیمایش
print("_____________________________________")
thisdict15={
"brand":"ford",
"model":"mustang",
"year":"1964"}
for x in thisdict15:
   print(x)
#    نوع سوم از پیمایش
print("_____________________________________")
thisdict16={
"brand":"ford",
"model":"mustang",
"year":"1964"}
for x in thisdict16:
   print(x,thisdict16[x])
print("---------------------------------------------------------------------------------------------")
# کپی در دیکشنری
# روش اول
thisdict17={
"brand":"ford",
"model":"mustang",
"year":"1964"}
dx=thisdict17.copy()
print(dx)
print("_____________________________________")
# روش دوم
thisdict18={
"brand":"ford",
"model":"mustang",
"year":"1964"}
my_dict=dict(thisdict18)
print(my_dict)
print("---------------------------------------------------------------------------------------------")
# دیکشنری های تو در تو
myfamily={
  "child":{
     "name":"nima",
   "year":2004
},
"child2":{
     "name":"zahra",
     "year":2005
},
"child3":{
     "name":"maryam",
     "year":2009
}
}
print(myfamily)
# نوع دیگری از دیکشنری های تودر تو
print("_____________________________________")
child={
   "name":"nima",
   "year":2004
}
child2={
   "name":"zahra",
   "year":2005
}
child3={
    "name":"maryam",
    "year":2009
}
myfamily1={
   "child":child,
  "child2":child2,
  "child3":child3
  }

print(myfamily1)
# دسترسی به ایتم ها در دیکشنری های تو در تو
myfamily2={
"child":{
   "name":"nima",
   "year":2004
},
"child2":{
   "name":"zahra",
   "year":2005
},
"child3":{
    "name":"maryam",
    "year":2009
}}
print()
print(myfamily2["child2"]["name"])
print("---------------------------------------------------------------------------------------------")
# پیمایش در دیکشنری
myfamily3={
"child":{
   "name":"nima",
   "year":2004
},
"child2":{
   "name":"zahra",
   "year":2005
},
"child3":{
    "name":"maryam",
    "year":2009
}}
for x,object in myfamily3.items():
   print(x)
   for y in object:
      print(y+":",object[y])