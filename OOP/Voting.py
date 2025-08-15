class Vote:
   def __init__(self,name,age):
    self.name=name
    self.age=age
    self.votes=0
   def remove(self):
    self.name=None
    self.age=None
    self.votes=0
   def vote(self):
     self.votes+=1
   def iswinner(self,other_canidate):
      if(self.votes>other_canidate.votes):
        print(f"yes {self.name} is the winner")
      elif(self.votes==other_canidate.votes):
        print("Tie")
      else:
        print(f"No{other_canidate.name}is the winner")


candidate1=Vote("Mohammed",45)
candidate2=Vote("Kareem",48)
candidate1.vote()
candidate1.vote()
candidate2.vote()
candidate1.winner(candidate2)