aliens = []
for alien_number in range(30):
  new_alien = {'color':'green','point':5,'speed':'slow'}
  aliens.append(new_alien)

for alien in aliens[:3]:
  if alien['color']=='green':
    alien['color']='red'
    alien['point']=10
    alien['speed']='medium'
  elif alien['color']=='red':
    alien['color']='yellow'
    alien['point']=15
    alien['speed']='fast'
for alien in aliens:
  print(alien)
print()
print(f"Total number of Aliens:{len(aliens)}")