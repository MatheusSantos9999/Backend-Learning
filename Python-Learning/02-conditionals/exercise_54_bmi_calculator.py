""" Calculates the BMI and shows the corresponding weight category """

height = int(input('\nEnter your height in cm: '))
weight = float(input('Enter your weight in kg: '))


height_meters = height/100


bmi = weight/(height_meters * height_meters)


if bmi < 18.5:
    print(f'Your BMI is: {bmi:.2f} and you are underweight')

elif bmi >= 18.5 and bmi <= 25:
    print(f'Your BMI is {bmi:.2f} and you are within the ideal weight')

elif bmi >= 25 and bmi <= 30:
    print(f'Your BMI is {bmi:.2f} and you are overweight')

elif bmi >= 30 and bmi <= 40:
    print(f'Your BMI is {bmi:.2f} and you are obese')
else:
    print(f'Your BMI is {bmi:.2f} and you are morbidly obese')

