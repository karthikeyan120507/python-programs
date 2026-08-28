class Node:
    def __init__(self,d):
        self_data=d
        self.next=None
class Linkedlist:
    def __init__(self):
        self.head=None
    def insertend(self,x):
        newnode=Node(x)
        if self.head is None:
            self.head=newnode
            return
        curr=self.head
        while curr.next!=None:
            curr=curr.next
        curr.next=newnode
    def printlist(self):
        curr=self.head
        while curr!=None:
            print(curr.data,end=" ")
            curr=curr.next
        print()