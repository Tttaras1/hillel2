# Create mechanism for generating pair values from 0 to n numbers
# Class and generator


from decimal import Decimal


class PairValuesIterator:
    def __init__(self, n: int) -> None:
        self._state = 1
        self._max = n

    def __iter__(self):
        return self

    def __next__(self) ->  int:
        while self._state <= self._max:
            if self._state % 2 == 0:
                result = self._state
                self._state += 1
                return result

            self._state += 1

        raise StopIteration
    
def pairValuesGenerator(n: int):
    _state = 1
    while _state <= n:
        if _state % 2 == 0:
            result = _state
            _state += 1
            yield result

        _state += 1


numss = PairValuesIterator(99)

# for n in numss:
#     print(n)


generatorFn = pairValuesGenerator(99)
for n in generatorFn:
    print(n)
