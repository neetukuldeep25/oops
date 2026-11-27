#  session 18
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(self.name, "makes a sound")


class Dog(Animal):
    def speak(self):
        print(self.name, "says Woof!")


class Cat(Animal):
    def speak(self):
        print(self.name, "says Meow!")


# Create one object of each class
dog = Dog("Tommy")
cat = Cat("Kitty")

dog.speak()
cat.speak()




# session19

class Pen:
    def write(self):
        print("Pen is writing with ink")


class Pencil:
    def write(self):
        print("Pencil is writing with graphite")


class Marker:
    def write(self):
        print("Marker is writing with bold ink")


# Create one object of each class
items = [Pen(), Pencil(), Marker()]

# Call write() using a loop
for item in items:
    item.write()









# session 2

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self._salary = salary  # Protected variable

    def pay(self):
        return self._salary

    def __str__(self):
        return f"{self.name} - Pay: {self.pay()}"


class Manager(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)
        self.bonus = bonus

    def pay(self):
        return super().pay() + self.bonus


class Intern(Employee):
    def __init__(self, name, hours):
        super().__init__(name, 0)
        self.hours = hours

    def pay(self):
        return self.hours * 200


class Company:
    def __init__(self):
        self.people = []

    def add(self, person):
        self.people.append(person)

    def show_all(self):
        for person in self.people:
            print(person.name, ":", person.pay())

    def total_payroll(self):
        return sum(person.pay() for person in self.people)


# Create employees
asha = Employee("Asha", 30000)
rohit = Manager("Rohit", 50000, 10000)

# Create company
company = Company()

company.add(asha)
company.add(rohit)

# Display employees
company.show_all()

# Display total payroll
print("Total Payroll:", company.total_payroll())
