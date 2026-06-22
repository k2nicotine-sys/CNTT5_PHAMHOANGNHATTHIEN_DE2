from tabulate import tabulate
class Player:
    def __init__(self,id, name , speed_score, technique_score, goal_score):

        self.id = id
        self.name = name 
        self.speed_score = speed_score
        self.technique_score = technique_score
        self.goal_score = goal_score

        self.average_score = 0
        self.performance_type = ""

        self.caculate_average()
        self.classify_performance()

    def caculate_average(self):
        self.average_score = self.speed_score * 0.3 + self.technique_score * 0.4 + self.goal_score * 0.3

    def classify_performance(self):
        if self.average_score <5 :
            self.performance_type = "du bi yeu "
        elif self.average_score < 6.5:
            self.performance_type = "trung binh"
        elif self.average_score <8 :
            self.performance_type = "tot"
        else :
            self.performance_type = "ngoi sao"


class PlayerManager:
    def __init__(self):
       self.players = [
           Player("PL01", "NHAT THIEN", 8, 6, 7),
           Player("PL02", "DONG THIEN",10 ,9, 8)
       ]

    def show_all(self):
        if len(self.players) == 0 :
            print("danh sach rong")
            return
        table = []
        for i in self.players:
            table.append([
                i.id,
                i.name,
                i.speed_score,
                i.technique_score,
                i.technique_score,
                i.average_score,
                i.performance_type
            ])
        print(tabulate(table,headers=["ma cau thu", "ten cau thu", "diem toc do", "diem ki thuat", " diem ghi ban" , "phong do trung binh", "Phan loai phong do"],
                           tablefmt= "grid"))

    def add_player(self):
        new_id = input("moi nhap ma cau thu moi").upper()
        if new_id == "":
            print("khong duoc de ma trong")
            return
        for i in self.players:
            if i.id == new_id:
                print("khong duoc de ma trung lap")
                return
        new_name = input("moi nhap ten cau thu moi ").upper()
        if new_name == "":
            print("khong duoc de ten cau thu trong")
            return
        try:
            new_speed = int(input("moi nhap diem toc do"))
            new_technique = int(input("moi nhap diem ki thuat"))
            new_goal = int(input("moi nhap diem ghi ban"))
            if 0 < new_speed < 10 and 0 < new_technique <10 and 0< new_goal <10:
                print ("vui long nhap so diem tu 0 den 10")
        
                return
        except ValueError:
            print("vui long nhap dung gia tri")
            return
        
        new_player = Player(
            new_id,
            new_name,
            new_speed,
            new_technique,
            new_goal
        )
        self.players.append(new_player)
        print("them cau thu moi thanh cong")
        
    def update_Player(self):
        update_id = input("nhap cau thu can cap nhat").upper()

        for i in self.players:
            if i.id == update_id:

                try:
                    i.speed_score = float(input("nhap so diem toc do "))
                    i.technique_score = float(input("nhap so diem ki thuat "))
                    i.average_score = int(input("nhap so diem ghi ban"))
                except ValueError:
                    print("du lieu khong hop le")
                    return

                i.caculate_average()
                i.classify_performance()

                print("cap nhat thanh cong")
                return

        print("khong tim thay ma cau thu !")


    def delete_player(self):
        delete_id = input("nhap ma cau thu can xoa: ").upper()

        for i in self.players:
            if i.id == delete_id:

                choose = input(
                    "ban co chac la muon xoa khong (Y/N): ").upper()
                if choose == "Y":
                    self.players.remove(i)
                    print("xoa thanh xong")
                else:
                    print("xoa khong thanh cong")

                return

    print("khong tim thay ma cau thu")

    def search_player(self):
        print("""
1.tim theo ten gan dung
2. tim theo ma
3.thoat
""")
        choose=input("nhap lua chon")
        match choose:
            case "1":
                lst=[]
                new_name=input("nhap vao ten").upper()
                for i in self.players:
                    if new_name in i.name:
                        lst.append([
                i.id,
                i.name,
                i.speed_score,
                i.technique_score,
                i.technique_score,
                i.average_score,
                i.performance_type
                        ])
                print(tabulate(lst,headers=["ma cau thu", "ten cau thu", "diem toc do", "diem ki thuat", " diem ghi ban" , "phong do trung binh", "Phan loai phong do"],
                           tablefmt= "grid"))

            case "2":
                lst=  []
                new_id = input("nhap vao ma ").upper()
                for i in self.players:
                    if new_id == i.id:
                        lst.append([
                i.id,
                i.name,
                i.speed_score,
                i.technique_score,
                i.technique_score,
                i.average_score,
                i.performance_type
                        ])
                print(tabulate(lst,headers=["ma cau thu", "ten cau thu", "diem toc do", "diem ki thuat", " diem ghi ban" , "phong do trung binh", "Phan loai phong do"],
                           tablefmt= "grid"))
                    
            case"3" :
                print("thoat truong chinh")

    















Manager = PlayerManager()


def menu():
    while True:
        choice = input("""
            ================ MENU ================
1. Hiển thị danh sách cầu thủ
2. Thêm cầu thủ mới
3. Cập nhật thông tin cầu thủ
4. Xóa cầu thủ
5. Tìm kiếm cầu thủ
6. Thoát
=====================================
Nhập lựa chọn của bạn:


""")
        match choice:
            case "1" :
                Manager.show_all()
            case "2" :
                Manager.add_player()
            case "3" :
                Manager.update_Player()
            case "4" :
                Manager.delete_player()
            case "5" :
                Manager.search_player()

            case "6" :
                print("thoat chuong trinh ")
                break
            case _:
                print("vui lonh nhap gia tri hop le")
                continue



menu()