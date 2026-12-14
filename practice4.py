game = {
  'football':'mbappe',
  'cricket':['kane willasiom','David miller','Travis head'],
}

print(f"Worldcup is the {game['football']}-where"  "he scored hat-trick!")

for crickets in game['cricket']:
  print(f"{crickets} is Love....")

print()
Program ={
  'Safhal':['C++','html','JS'],
  'kashish':['C++','python','C'],
  'prakash':['html','css','js'],
  'nirmal':['#C']
}

for name, language in Program.items():
  print(f"The person name is {name.title()} Developer Language is::")
  for languages in language:
    print(f"\t{languages.title()}")
    
print()

#Dictionary in Dictionary
#OUTPUT SAMPLE
#Username: aeinstein
#    Full name: Albert Einstein
#    Location: Princeton
users = {
    'kashish':{
        'first-name':'kashish',
        'last-name':'sunar',
        'location':'Lumbini',
    },
    'ram':{
        'first-name':'ram',
        'last-name':'shreath',
        'location':'america',
    },
}
for user, user_info in users.items():
    print(f"Username:{user}")
    name = f"name::{user_info['first-name']} {user_info['last-name']}"
    place = f"{user_info['location']}"
    
    print(f"\tFull name::{name}")
    print(f"\tLocation::{place}")