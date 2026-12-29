class Solution:
    def calPoints(self, operations: List[str]) -> int:
        calculate = ["+", "D", "C"]
        record = []
        index_record = 0
        for i in range(0, len(operations)):
            if operations[i] not in calculate:
                record.append(int(operations[i]))
                index_record += 1
            elif operations[i] == "+":
                record.append(record[index_record-1] + record[index_record-2])
                index_record += 1
            elif operations[i] == "D":
                record.append(record[index_record-1] * 2)
                index_record += 1
            elif operations[i] == "C":
                record.pop()
                index_record -= 1
        return sum(record)
