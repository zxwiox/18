import random


class Monster:
    def __init__(self, name, hp, dmg):
        self.__name = name
        self.__hp = hp
        self.__dmg = dmg

    def get_name(self):
        return self.__name
    
    def get_hp(self):
        return self.__hp
    
    def get_dmg(self):
        return self.__dmg
    
    def set_hp(self, value):
        if value < 0:
            self.__hp = 0
        else:
            self.__hp = value

    def is_alive(self):
        return self.get_hp() > 0
    
    def show_status(self):
        print(f'{self.get_name()} HP: {self.get_hp()}')

    def take_damage(self, damage):
        self.set_hp(self.get_hp() - damage)

    def attack_hunter(self, hunter):
        hunter.set_hp(hunter.het_hp() - self.get_dmg())


m = Monster("Зомби", 100, 10)
m.show_status()    
m.set_hp(-50)
m.show_status()    
print(m.is_alive())
print('----------------------------------')


class Zombie(Monster):
    def __init__(self, name = 'Зомби'):
        super().__init__(name, 120, 10)
    def take_damage(self, damage):
        self.set_hp(self.get_hp() - damage)
        print(f'{self.get_name()} получает {damage} урона, hp: {self.get_hp()}')
        print('----------------------------------')

class Vampire(Monster):
    def __init__(self, name = 'Вампир'):
        super().__init__(name, 80, 15)
    def take_damage(self, damage):
        pogloshaet = 5
        actual_damage = max(0, damage - pogloshaet)
        self.set_hp(self.get_hp() - actual_damage)
        print(f'{self.get_name()} поглощает {pogloshaet} урона, получено {actual_damage}, hp: {self.get_hp()}')
        print('----------------------------------')
class Ghost(Monster):
    def __init__(self, name = 'Призрак'):
        super().__init__(name, 60, 20)
    def take_damage(self, damage):
        if random.random() < 0.3:
            print(f'{self.get_name()} уклоняется от атаки ')
            print('----------------------------------')
        else:
            self.set_hp(self.get_hp() - damage)
            print(f'{self.get_name()} получает {damage} урона. hp: {self.get_hp()}')
            print('----------------------------------')

class Werewolf(Monster):
    def __init__(self, name = 'Оборотень'):
        super().__init__(name, 100, 25)
        self.__transform = False
    def take_damage(self, damage):
        self.set_hp(self.get_hp() - damage)
        print(f'{self.get_name()} получает {damage}, hp: {self.get_hp()}')
        if self.get_hp() < 50 and not self.__transform:
            self.__transform = True
        print(f'{self.get_name()} трансформировался')
        print('----------------------------------')


v = Vampire("Дракула")
v.take_damage(30)
# Дракула поглощает 5 урона! Получено: 25. HP: 55

z = Zombie("Зомби")
z.take_damage(30)
# Зомби теряет конечность! Получено: 30. HP: 90

g = Ghost("Призрак")
g.take_damage(30)

w = Werewolf("Оборотень")
w.take_damage(60)


class Weapon:
    def __init__(self, name):
        self.name = name
    def use(self, monster):
        pass

class SilverSword(Weapon):
    def __init__(self):
        super().__init__('Серебряный меч')
    def use(self, monster):
        damage = 30
        print(f'Охотник наносит удар {self.name}, ({damage} урона)')
        monster.take_damage(damage)


class HolyWater(Weapon):
    def __init__(self):
        super().__init__('Святая вода')
    def use(self, monster):
        damage = 20
        print(f'Охотник наносит удар {self.name}, ({damage} урона)')
        monster.take_damage(damage)


class CrossbowBolt(Weapon):
    def __init__(self):
        super().__init__('Арбалет с болтом')
    def use(self, monster):
        damage = 25
        print(f'Охотник наносит удар {self.name}, ({damage} урона)')
        monster.take_damage(damage)

weapons = [SilverSword(), HolyWater(), CrossbowBolt()]
zombie = Zombie("Зомби")
for w in weapons:
    w.use(zombie)
# Полиморфизм: один цикл — три разных удара!
pass