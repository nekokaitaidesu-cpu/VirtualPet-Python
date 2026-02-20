#共通のもの（VirtualPet の略＝vp）
#name=名前、hp=現在体力、maxhp=最大体力
class vp:
    def __init__(self,name,hp,maxhp):
        #コンストラクタ
        print (name+"が生成された（コンストラクタ）")
        print()
        self.name=name    #self.〇〇は生成されたオブジェクト内の変数
        self.hp=hp
        self.maxhp=maxhp

    def sleep(self):
        #寝るというメソッド
        print(self.name + ":良く寝た")
        self.hp=self.maxhp

    def printinfo(self):
        #情報出力メソッド
        print("状態出力")
        print("名前:"+self.name + " 体力/最大体力: " +str(self.hp) + "/" +str(self.maxhp))

    def move(self):
        pass

#犬だけ（VirtualDog＝vdog）
class vdog(vp):
    def move(self):
        #散歩したメソッド
        if self.hp<10:
            print(self.name+":疲れて歩けない")
        else:
            print(self.name+":歩いたよ　体力-10、最大体力+1")
            self.hp=self.hp-10
            self.maxhp=self.maxhp+1

#鳥だけ（VirtualBird＝vbird）
class vbird(vp):
    def move(self):
        #散歩したメソッド
        if self.hp<10:
            print(self.name+":疲れて飛べない")
        else:
            print(self.name+":飛んだよ　体力-10、最大体力+1")
            self.hp=self.hp-10
            self.maxhp=self.maxhp+1

#vdog、vbirdとも vp(VirtualPet)クラスを継承している
#よって両方のクラスとも sleep()や printinfo()が使える
#move()は vdog、vbird 両方に存在する

#インスタンス生成する
pet=[vdog("タロ",50,100),
     vdog("ジロ",5,80),
     vbird("ピヨ",30,60)]

endf=True
#インスタンスメソッドを動かす
while endf:
    for p in pet:
        c=input(p.name+":コマンドを入力してね　0:情報 1:散歩 2:寝る 9:終了")
        if c=="0":
            p.printinfo()
        elif c=="1":
            p.move()
        elif c=="2":
            p.sleep()
        elif c=="9" :
            endf=False
            print("終了します")
            break
        else:
            print("error")
        print()
