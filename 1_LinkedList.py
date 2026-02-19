class Node:
    def __init__(self, data=None, next=None):
        self.data = data
        self.next = next


class LinkedList:
    def __init__(self):
        self.head = None

    # -------------------------
    # Print Linked List
    # -------------------------
    def print(self):
        if self.head is None:
            print("Linked list is empty")
            return

        itr = self.head
        llst = ""
        while itr:
            llst += str(itr.data)
            if itr.next:
                llst += " --> "
            itr = itr.next
        print(llst)

    # -------------------------
    # Insert at Beginning
    # -------------------------
    def insert_at_beginning(self, data):
        node = Node(data, self.head)
        self.head = node

    # -------------------------
    # Insert at End
    # -------------------------
    def insert_at_end(self, data):
        if self.head is None:
            self.head = Node(data)
            return

        itr = self.head
        while itr.next:
            itr = itr.next

        itr.next = Node(data)

    # -------------------------
    # Insert Multiple Values
    # -------------------------
    def insert_values(self, data_list):
        self.head = None
        for data in data_list:
            self.insert_at_end(data)

    # -------------------------
    # Get Length
    # -------------------------
    def get_length(self):
        count = 0
        itr = self.head
        while itr:
            count += 1
            itr = itr.next
        return count

    # -------------------------
    # Remove by Index
    # -------------------------
    def remove_at(self, index):
        if index < 0 or index >= self.get_length():
            raise Exception("Invalid Index")

        if index == 0:
            self.head = self.head.next
            return

        itr = self.head
        count = 0
        while itr:
            if count == index - 1:
                itr.next = itr.next.next
                break
            itr = itr.next
            count += 1

    # -------------------------
    # Insert at Index
    # -------------------------
    def insert_at(self, index, data):
        if index < 0 or index > self.get_length():
            raise Exception("Invalid Index")

        if index == 0:
            self.insert_at_beginning(data)
            return

        itr = self.head
        count = 0
        while itr:
            if count == index - 1:
                node = Node(data, itr.next)
                itr.next = node
                break
            itr = itr.next
            count += 1

    # -------------------------
    # Insert After Value
    # -------------------------
    def insert_after_value(self, data_after, data_to_insert):
        itr = self.head
        while itr:
            if itr.data == data_after:
                node = Node(data_to_insert, itr.next)
                itr.next = node
                return
            itr = itr.next

        print("Value not found in list")

    # -------------------------
    # Remove by Value
    # -------------------------
    def remove_by_value(self, data):
        if self.head is None:
            return

        if self.head.data == data:
            self.head = self.head.next
            return

        itr = self.head
        while itr.next:
            if itr.next.data == data:
                itr.next = itr.next.next
                return
            itr = itr.next

        print("Value not found in list")

    # -------------------------
    # Search
    # -------------------------
    def search(self, key):
        itr = self.head
        index = 0
        while itr:
            if itr.data == key:
                return index
            itr = itr.next
            index += 1
        return -1

    # -------------------------
    # Reverse Linked List
    # -------------------------

    def reverse(self):
        prev = None
        current = self.head
        while current:
            next = current.next
            current.next = prev
            prev = current
            current = next
        self.head = prev


    
ll = LinkedList()

ll.insert_values([10, 20, 30, 40])
ll.print()

ll.insert_at(2, 25)
ll.print()

ll.remove_by_value(30)
ll.print()

print("Index of 40:", ll.search(40))

ll.reverse()
ll.print()

