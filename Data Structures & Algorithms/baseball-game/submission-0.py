class Solution:
    def calPoints(self, operations: List[str]) -> int:
        rec = []

        for i in range(len(operations)):
            op = operations[i]

            if op == 'C':
                rec.pop(-1)
            elif op == '+':
                add = rec[len(rec) - 1] + rec[len(rec) - 2]
                rec.append(int(add))
            elif op == 'D':
                double = rec[len(rec) - 1] * 2
                rec.append(int(double))
            else:
                rec.append(int(op))

        print(rec)
        return sum(rec)

        