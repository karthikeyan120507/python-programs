class Mobile:
    def ringtone(self):
        print("ringing")
    def camera(self):
        print("photo")
class Vivo(Mobile):
    def quality(self):
        print("camera quaality is good")
ob=Vivo()
ob.ringtone()
ob.camera()
ob.quality()
