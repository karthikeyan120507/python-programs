class A:
    def __init__(self):
        print("leveling")
class B(A):
    def __init__(self):
        print("solo")
        super().__init__()
ob=B()