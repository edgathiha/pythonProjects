import random
player_hp = 100
enemy_hp = 90
roundCount = 0
fleeSuccess = False
print('Quest: Defeat the Enemy!')
print()

while player_hp > 0 and enemy_hp > 0:
  roundCount+= 1
  print(f'Round {roundCount} Start!')
  print(f'Your HP: {player_hp}')
  print(f'Enemy HP: {enemy_hp}')

#playerActions
  while True:
    print('Choose Action: ')
    print('  1) Attack')
    print('  2) Heal')
    print('  3) Flee from Battle (Success rate: 8%)')
    action = int(input())
    print()

    if (action == 1):
      attack = random.randint(10,20)
      enemy_hp -= attack
      print(f'You dealt {attack} damage to the enemy!')
      break

    elif (action == 2):
      heal = 12
      if (player_hp == 100):
        print('You are already at full health!') 
      elif (player_hp >= 88):
        player_hp = 100
        print(f'You healed {heal}HP!')
      else:
        player_hp += heal
        print(f'You healed {heal}HP!')
      break

    elif (action == 3):
      fleeChance = random.randint(1,100)
      if(fleeChance <= 8):
        fleeSuccess = True
        print('You have successfully fled from battle!')
        print('Quest Failed....:(')
      else:
        print('The Enemy have caught up to you!')
        print('Failed to flee!')
      break
    else:
      print('Invalid Choice! Choose 1-3.')
      
  if (fleeSuccess == True):
    break

#checkAfterPlayerActions
  if (enemy_hp <= 0):
    print('Quest Successful: You have defeated the enemy!')
    break

#enemyAction
  print()
  enemyAttack = random.randint(8,25)
  player_hp -= enemyAttack
  print(f'The enemy dealt {enemyAttack} to you!')

#checkAfterEnemyActions
  if (player_hp <= 0):
    print('Quest Failed: You died.....!')
    break

  print()
  print('Round Ends!')
  print()