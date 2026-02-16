class Node:
    def __init__(self,data=None,next=None,prev=None) -> None:
        self.data = data
        self.prev = prev
        self.next = next
class DoubleLinkedList:
    def __init__(self) -> None:
        self.head = None

    def insert_at_begining(self,data):
        node = Node(data,self.head)
        if self.head is not None:
            self.head.prev = node
        self.head = node

    def insert_at_end(self,data):
        if self.head == None:
            self.head = Node(data)
            return
        itr = self.head
        while itr.next:
            itr = itr.next
        node = Node(data,None,itr)
        itr.next = node

    def insert_values(self,data_list):
        self.head = None
        for data in data_list:
            self.insert_at_end(data)
    


        

    
    def print_forward(self):
        if self.head == None:
            print("The Double Linked List is empty")
        itr = self.head
        dllstr = ''
        while itr:
            
            dllstr = dllstr + str(itr.data)
            if itr.next:
                dllstr += '-->'
            itr = itr.next
        print(dllstr)

    def print_backward(self):
        itr = self.head
        while itr.next:
            itr = itr.next
        dllstr = ''
        while itr:
            dllstr += str(itr.data) + '-->'
            itr = itr.prev
        print("Link list in reverse: ", dllstr)
    
    def get_len(self):
        cnt = 0
        itr = self.head
        while itr:
            itr = itr.next
            cnt += 1
        return cnt

    def remove_at(self,index):
        if index<0 or index>=self.get_len():
            raise Exception("invalid index")
        itr = self.head
        cnt = 0
        while itr :
            if cnt == index -1:
                itr.next = itr.next.next
                itr.next.prev = itr
                break
            cnt += 1
            itr = itr.next
    def insert_at(self,index,data):
        if index<0 or index>= self.get_len():
            raise Exception("invalid index")
        if index == 0:
            self.insert_at_begining(data)
            return
        itr = self.head
        cnt = 0
        while itr:
            if cnt == index-1:
                itr.next = Node(data,itr.next,itr)
            itr = itr.next
            cnt += 1
    
        


dllst = DoubleLinkedList()
dllst.insert_at_begining(3)
dllst.insert_at_begining(2)
dllst.insert_at_begining(1)
dllst.insert_at_end(4)
dllst.insert_values([5,6,7,8,9,10])
print(dllst.get_len())
dllst.print_forward()
dllst.remove_at(2)
dllst.print_forward()
dllst.insert_at(3,15)
dllst.print_forward()
dllst.print_backward()

