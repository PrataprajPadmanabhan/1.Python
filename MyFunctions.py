class MyFunctions():
    def subfields():
        ai_subfields=("Machine Learning","Neural Networks","Neural Networks","Vision", "Robotics","Speech Processing","Natural Language Processing")
        print("Sub-fields in AI are: ")
        for temp in ai_subfields:
            print(temp)
        
    def checkEvenOdd(num):
        if(num%2==0):
            print(num, "is a even number")
        else:
            print(num, "is a odd number")

    def getMarriageEligibility(gender,age):
        if(gender=="Male"):
            if(age>20):
                print("Eligible for Marriage")
            else:
                print("Not eligible for Marriage")
        elif(gender=="Female"):
            if(age>17):
                print("Eligible for Marriage")
            else:
                print("Not eligible for Marriage")
        else:
            print("Wrong input! Enter a valid gender")

    @staticmethod
    def percentage(total):
        print("Percentage: ",(total/500)*100)

   
    def area(base,height):
        tri_area=(base*height)/2
        print("Height: ",height)
        print("base: ",base);
        print("Area formula: (Height*Base)/2" )   
        print("Area of triangle: ",tri_area)
   
    
    def perimeter(side1,side2,side3):
        per=(side1+side2+side3)
        print("Side1: ",side1)
        print("Side2: ",side2)
        print("Side3: ",side3)
        print("Perimeter formula: side1+side2+side3")
        print("Perimeter of triangle: ",per)

    @staticmethod
    def triangle():
        base=int(input("Enter base length of triangle: "))
        height=int(input("Enter height of triange: "))
        side1=base
        side2=int(input("Enter side 2 length: "))
        side3=int(input("Enter side 3 length: "))
        MyFunctions.area(base,height)
        MyFunctions.perimeter(side1,side2,side3)