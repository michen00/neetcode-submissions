class LinkedList:
    
    def __init__(self):
        self._list = []


    def get(self, index: int) -> int:
        try:
            value = self._list[index]
        except IndexError:
            return -1
        return value
        

    def insertHead(self, val: int) -> None:
        self._list = [val] + self._list        


    def insertTail(self, val: int) -> None:
        self._list.append(val)


    def remove(self, index: int) -> bool:
        try:
            del self._list[index]
        except IndexError:
            return False
        return True  
        

    def getValues(self) -> List[int]:
        return self._list
        
