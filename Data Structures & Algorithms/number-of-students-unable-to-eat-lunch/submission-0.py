class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:

        queue = Counter(students)
        res = len(students)

        for sandwich in sandwiches:
            if queue[sandwich] > 0:
                queue[sandwich] -= 1
                res -= 1
            else:
                break
        
        return res



        
            


        