class DynamicArray:
    
    def __init__(self, capacity: int):
        self._array = [None] * capacity


    def get(self, i: int) -> int:
        return self._array[i]


    def set(self, i: int, n: int) -> None:
        self._array[i] = n


    def pushback(self, n: int) -> None:
        if self._array.count(None) == 0:
            self.resize()
        for i, v in enumerate(self._array):
            if v is None:
                break
        self._array[i] = n


    def popback(self) -> int:
        # for i in reversed(range(len(self._array))):
        #     if (value := self._array[i]) is not None:
        #         self._array[i] = None
        #         return value
        for i in range(len(self._array)):
            if (value := self._array[~i]) is None:
                continue
            self._array[~i] = None
            break
        return value


    def resize(self) -> None:
        self._array.extend(len(self._array) * [None])


    def getSize(self) -> int:
        return len(self._array) - self._array.count(None)


    def getCapacity(self) -> int:
        return len(self._array)
