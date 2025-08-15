class phone:
  def __init__ (self,name,number):
    self.name=name
    self.number=number
    self.contacts={}
  def add(self,name,number):
    if number in self.contacts.values():
      for temp_name,num in self.contacts.items():
       if num==number:
        print(f"{number} is already there with name {temp_name}")
    else:
      print("Added successfully")
      self.contacts.update({name:number})
  def remove(self,name):
    if name in self.contacts:
       print(f"{name} is deleted")
       self.contacts.pop(name)
    else:
       print("item not found")  
  def make_call(self,name):
    if name in self.contacts:
      print(f"calling {name}")
    else:
      print(f"{name} is not in storage")
  def show_contacts(self):
      print(self.contacts)
###############################TEST##
my_phone=phone("User","12535")      
my_phone.add("Alice", "555-5678")
my_phone.add("Bob", "555-8765")
my_phone.add("Alice", "555-5678")  # Should show duplicate message

print("\nCurrent contacts:")
my_phone.show_contacts()

print("\nMaking calls:")
my_phone.make_call("Alice")
my_phone.make_call("Charlie")  # Non-existent contact
print("\nRemoving contacts:")
my_phone.remove("Bob")
my_phone.remove("Dave")  # Non-existent contact
my_phone.add("Mohammed Ali","01008060")
print("\nFinal contacts:")
my_phone.show_contacts()
###################################################################################
class camera:
  def __init__(self,brand):
    self.brand=brand
    self.storage=[]
  def take_picture(self):
    print("picture is taken succcessfully")
####################test
phone1=camera('xiaomi')
phone1.take_picture()
####################
class samsung(phone):
  def __init__(self,name,number):
    super().__init__(name, number)
    self.name=name
    self.number=number
###########test################
myphone2=samsung('Mahmoud',"01003560889")
myphone2.add("Mensho","0105442233")
myphone2.show_contacts()
myphone2.add("Mo salah","0105442233")
##############################
