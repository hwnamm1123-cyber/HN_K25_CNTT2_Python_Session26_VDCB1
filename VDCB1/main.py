import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

class Character:
    # định nghĩa thuộc tính
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power

class Warrior(Character):
    #  hàm kế thừa và bổ sung
    def __init__(self, name, hp, attack_power,bonus_armor):
        super().__init__(name, hp, attack_power)
        self.bonus_armor = bonus_armor

    def get_total_power(self):
        # sm chiến đấu
        return self.attack_power + self.bonus_armor
    
    # sửa lỗi 2 - nạp chồng toán tử lớn hơn
    def __gt__(self, other):
        if not isinstance(other, Warrior):
            return NotImplemented
        return self.get_total_power() > other.get_total_power()
    

if __name__ == "__main__":
    w1 = Warrior("Arthur", 1000, 150, 50)
    w2 = Warrior("Lancelot", 900, 180, 10)
    
    print(f"Chiến binh {w1.name} xuất trận!")

    if w1 > w2:
        print(f"{w1.name} mạnh hơn {w2.name}!")
    else:
        print(f"{w2.name} mạnh hơn hoặc hòa!")