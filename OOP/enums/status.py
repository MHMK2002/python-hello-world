from enum import Enum


class Status(Enum):
    PENDING = 'PENDING'
    COMPLETE = 'COMPLETE'
    FAILED = 'FAILED'

    def is_final(self):
        return self in [Status.COMPLETE, Status.FAILED]


class Payment:
    def __init__(self, amount: float, status: Status):
        self.amount = amount
        self.status = status


p1 = Payment(100.0, Status.COMPLETE)
p2 = Payment(50.0, Status.COMPLETE)
p3 = Payment(75.0, Status.COMPLETE)
p4 = Payment(20.0, Status.COMPLETE)

payments = [p1, p2, p3, p4]

for payment in payments:
    if payment.status is Status.COMPLETE:
        print(f'Payment of {payment.amount} is completed.')


print('\n\n\n\n')

##################################################################################

# is vs ==


l1 = [1, 2, 3, 4]
l2 = [1, 2, 3, 4]

print(l1 == l2)
print(l1 is l2)


print('\n\n\n\n')

##################################################################################


for status in Status:
    print(status)

print('\n\n')

print(f'Is Final: {Status.COMPLETE.is_final()}')
print(f'Is Final: {Status.PENDING.is_final()}')
