<<<<<<< HEAD
class AdvancedCalculator:

	# Addition
	def add(self, num1, num2):
		return num1 + num2

	# Subtraction
	def subtract (self, num1, num2):
		return num1 - num2

	# Multiplication
	def multiply(self, num1, num2):
		return num1 * num2

	# Division
	def divide(self, num1, num2):

		try:
			return num1/num2
		except ZeroDivisionError:
			raise ZeroDivisionError('Cannot divide by zero.Please try again.')

	# calculate square root
	def find_square_root(self, num, guess = None):

			tol = 1e-12 # tolerence
			iter = 1000 # for total iteration

			if num < 0:
				raise ValueError('Cannot compute the square root for negative numbers.')

			elif num == 0:
				return 0.0

			elif num == 1:
				return 1.0

			if guess is None:
				guess = num if num < 1 else num / 2.0

			x_curr = float(guess)

			# Babylonian Method
			# x_next = (1/2) * (x + S/x)

			for _ in range(iter):
				x_next = (x_curr + (num/x_curr))/2
				if abs(x_next - x_curr) < tol:
					return x_next
				x_curr = x_next

			return x_curr
		

	# calculate factorial
	def find_factorial(self, num):

		if num < 0:
			raise ValueError('Cannot compute the factorial for negative numbers')

		if num == 1 or num == 0:
			return 1.0

		return num * self.find_factorial(num - 1)

	#calculate power
	def find_power(self, base, exponent):

		power = 1

		if exponent < 0:
			for _ in range(abs(exponent)):
				power *= base
			return 1 / power

		elif exponent > 0:
			for _ in range(int(exponent)):
				power *= base
			return power

		else: 
			return 1.0

	#calculate simple interest
	def calculate_simple_interest(self, principal, rate, time):
		
		# SI = (principal * rate * time)/100

		return (principal * rate * time)/100

	#calculate compound interest
	def calculate_compound_interest(self, principal, rate, time, period):

		# A = P(1 + r/n)^nt
		# where A is total amount

		base = 1 + (rate/period)
		exponent = period * time
		growth_factor = self.find_power(base, exponent)
		total_amount = principal * growth_factor

		return total_amount

	# compute nth-root
	def find_n_th_root(self, radicand, index, guess = None):

		tol = 1e-12
		iter = 1000

		if radicand < 0:
			if index % 2 == 0:
				raise ValueError('Cannot compute the even-index root of a negative number.')

		elif radicand == 0:
			return 0.0

		elif radicand == 1:
			return 1.0

		if guess is None:
			guess = radicand if radicand < 1.0 else max(1.0, radicand / float(index))

		x = float(guess)

		# Newton-Raphson Method
		# x_next = x - (f(x)/f'(x))
		# f(x) = x^n - num
		# f'(x) = nx^(n-1)

		for _ in range(iter):
			f_x = self.find_power(x, index) - radicand
			df_x = index * self.find_power(x, index-1)
			x_next = x - (f_x/df_x)
			if abs(x_next - x) < tol:
				return x_next
			x = x_next

		return x

	# compute logarithm
	def compute_log_base_a_b(self, a, b, num_decimal):

		# compute log_a(b) without using natural log
		# 1. find integer part : multiplying/dividing by 'a'.
		# 2. find fractional part : by checking factors a^(1/2), a^(1/4), a^(1/8) etc. using repeated square root.

		if a <= 1:
			raise ValueError('Base must be positive and not equal to 1.')
		if b <= 0:
			raise ValueError('Argument must be positive.')

		# 1. Integer part

		# if b is large: devide until you get in range[1, a)
		int_part = 0
		while b >= a:
			b = b / a
			int_part += 1
		#if b is small: multiply until you get in range[1, a)
		while b < 1.0:
			b *= a 
			int_part -= 1

		# now 1 <= b <= a

		# 2. Fractional part

		frac_part = 0.0
		root = self.find_square_root(a)

		for k in range(1, num_decimal + 1):
			if b >= root:
				b = b/root
				frac_part += 1/self.find_power(a, k)

			root = self.find_square_root(root)

		return int_part + frac_part

	# calucalate sine 
	def calculate_sine(self, degrees, terms):

		#convert degree into radian
		radian = degrees * (3.141592/180)

		# Maclaurin Series
		# sin(x) = x - (x^3/3!) + (x^5/5!) - (x^7/7!) +...

		x = radian
		sine = 0.0
		sign = 1 
		for i in range(terms):
			exponent = 2 * i + 1
			term = self.find_power(x, exponent)/self.find_factorial(exponent)
			sine += sign * term
			sign *= -1

		return sine

	# funciton to run all the operations
	def runOperations(self):

		while True:
			print('Please select an operation: \n1: Add\n2: Subtract\n3: Multiply\n4: Divide\n5: Square Root\n6: Factorial (n!)\n7: Power (x^y)\n8: Simple Interest\n9: Compound Interest\n10: nth-root\n11: log_base_a_b\n12: Sine(x)\n0: Exit')
			choice = input('Enter choice(0-12): ')

			if choice == '0':
				print('See you again!')
				break
			if choice not in ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12']:
				print('Invalid choice. Please choose correct option.')
				continue

			if choice == '1':
				number_1 = float(input('Enter first number: '))
				number_2 = float(input('Enter second number: '))
				print(f'Result: {self.add(number_1, number_2)}')
			elif choice == '2':
				number_1 = float(input('Enter first number: '))
				number_2 = float(input('Enter second number: '))
				print(f'Result: {self.subtract(number_1, number_2)}')
			elif choice == '3':
				number_1 = float(input('Enter first number: '))
				number_2 = float(input('Enter second number: '))
				print(f'Result: {self.multiply(number_1, number_2)}')
			elif choice == '4':
				number_1 = float(input('Enter first number: '))
				number_2 = float(input('Enter second number: '))
				print(f'Result: {self.divide(number_1, number_2)}')
			elif choice == '5':
				num = float(input('Enter the number: '))
				print(f'Result: {self.find_square_root(num)}')
			elif choice == '6':
				num = int(input('Enter the number: '))
				print(f'Result: {self.find_factorial(num)}')
			elif choice == '7':
				base = float(input('Enter the base: '))
				exponent = int(input('Enter the exponent: '))
				print(f'Result: {self.find_power(base, exponent)}')
			elif choice == '8':
				principal = int(input('Enter the principal amount: '))
				rate = float(input('Enter the interest rate (in %): '))
				time = float(input('Enter the number of years: '))
				result = self.calculate_simple_interest(principal, rate, time)
				print(f'Result: {result:.2f} Rs')
			elif choice == '9':
				principal = int(input('Enter the principal amount: '))
				rate = float(input('Enter the interest rate (in %): '))/100
				time = float(input('Enter the number of years: '))
				period = int(input('Enter the period: '))
				result = self.calculate_compound_interest(principal, rate, time, period)
				print(f'Result: {result:.2f} Rs')
			elif choice == '10':
				radicand = float(input('Enter the radicand: '))
				index = int(input('Enter the index: '))
				result = self.find_n_th_root(radicand, index)
				print(f'Result: {result}')
			elif choice == '11':
				base = int(input('Enter the base: '))
				argument = int(input('Enter the argument: '))
				result = self.compute_log_base_a_b(base, argument, num_decimal = 6)
				print(f'Result: {result}')
			elif choice == '12':
				degree = float(input('Enter the degree: '))
				terms = int(input('Enter how many terms you need: '))
				result = self.calculate_sine(degree, terms)
				print(f'Result: {result:.5f}')

			
			

if __name__ == '__main__':
	calc = AdvancedCalculator()
	calc.runOperations()
=======
class AdvancedCalculator:

	# Addition
	def add(self, num1, num2):
		return num1 + num2

	# Subtraction
	def subtract (self, num1, num2):
		return num1 - num2

	# Multiplication
	def multiply(self, num1, num2):
		return num1 * num2

	# Division
	def divide(self, num1, num2):

		try:
			return num1/num2
		except ZeroDivisionError:
			raise ZeroDivisionError('Cannot divide by zero.Please try again.')

	# calculate square root
	def find_square_root(self, num, guess = None):

			tol = 1e-12 # tolerence
			iter = 1000 # for total iteration

			if num < 0:
				raise ValueError('Cannot compute the square root for negative numbers.')

			elif num == 0:
				return 0.0

			elif num == 1:
				return 1.0

			if guess is None:
				guess = num if num < 1 else num / 2.0

			x_curr = float(guess)

			# Babylonian Method
			# x_next = (1/2) * (x + S/x)

			for _ in range(iter):
				x_next = (x_curr + (num/x_curr))/2
				if abs(x_next - x_curr) < tol:
					return x_next
				x_curr = x_next

			return x_curr
		

	# calculate factorial
	def find_factorial(self, num):

		if num < 0:
			raise ValueError('Cannot compute the factorial for negative numbers')

		if num == 1 or num == 0:
			return 1.0

		return num * self.find_factorial(num - 1)

	#calculate power
	def find_power(self, base, exponent):

		power = 1

		if exponent < 0:
			for _ in range(abs(exponent)):
				power *= base
			return 1 / power

		elif exponent > 0:
			for _ in range(int(exponent)):
				power *= base
			return power

		else: 
			return 1.0

	#calculate simple interest
	def calculate_simple_interest(self, principal, rate, time):
		
		# SI = (principal * rate * time)/100

		return (principal * rate * time)/100

	#calculate compound interest
	def calculate_compound_interest(self, principal, rate, time, period):

		# A = P(1 + r/n)^nt
		# where A is total amount

		base = 1 + (rate/period)
		exponent = period * time
		growth_factor = self.find_power(base, exponent)
		total_amount = principal * growth_factor

		return total_amount

	# compute nth-root
	def find_n_th_root(self, radicand, index, guess = None):

		tol = 1e-12
		iter = 1000

		if radicand < 0:
			if index % 2 == 0:
				raise ValueError('Cannot compute the even-index root of a negative number.')

		elif radicand == 0:
			return 0.0

		elif radicand == 1:
			return 1.0

		if guess is None:
			guess = radicand if radicand < 1.0 else max(1.0, radicand / float(index))

		x = float(guess)

		# Newton-Raphson Method
		# x_next = x - (f(x)/f'(x))
		# f(x) = x^n - num
		# f'(x) = nx^(n-1)

		for _ in range(iter):
			f_x = self.find_power(x, index) - radicand
			df_x = index * self.find_power(x, index-1)
			x_next = x - (f_x/df_x)
			if abs(x_next - x) < tol:
				return x_next
			x = x_next

		return x

	# compute logarithm
	def compute_log_base_a_b(self, a, b, num_decimal):

		# compute log_a(b) without using natural log
		# 1. find integer part : multiplying/dividing by 'a'.
		# 2. find fractional part : by checking factors a^(1/2), a^(1/4), a^(1/8) etc. using repeated square root.

		if a <= 1:
			raise ValueError('Base must be positive and not equal to 1.')
		if b <= 0:
			raise ValueError('Argument must be positive.')

		# 1. Integer part

		# if b is large: devide until you get in range[1, a)
		int_part = 0
		while b >= a:
			b = b / a
			int_part += 1
		#if b is small: multiply until you get in range[1, a)
		while b < 1.0:
			b *= a 
			int_part -= 1

		# now 1 <= b <= a

		# 2. Fractional part

		frac_part = 0.0
		root = self.find_square_root(a)

		for k in range(1, num_decimal + 1):
			if b >= root:
				b = b/root
				frac_part += 1/self.find_power(a, k)

			root = self.find_square_root(root)

		return int_part + frac_part

	# calucalate sine 
	def calculate_sine(self, degrees, terms):

		#convert degree into radian
		radian = degrees * (3.141592/180)

		# Maclaurin Series
		# sin(x) = x - (x^3/3!) + (x^5/5!) - (x^7/7!) +...

		x = radian
		sine = 0.0
		sign = 1 
		for i in range(terms):
			exponent = 2 * i + 1
			term = self.find_power(x, exponent)/self.find_factorial(exponent)
			sine += sign * term
			sign *= -1

		return sine

	# funciton to run all the operations
	def runOperations(self):

		while True:
			print('Please select an operation: \n1: Add\n2: Subtract\n3: Multiply\n4: Divide\n5: Square Root\n6: Factorial (n!)\n7: Power (x^y)\n8: Simple Interest\n9: Compound Interest\n10: nth-root\n11: log_base_a_b\n12: Sine(x)\n0: Exit')
			choice = input('Enter choice(0-12): ')

			if choice == '0':
				print('See you again!')
				break
			if choice not in ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12']:
				print('Invalid choice. Please choose correct option.')
				continue

			if choice == '1':
				number_1 = float(input('Enter first number: '))
				number_2 = float(input('Enter second number: '))
				print(f'Result: {self.add(number_1, number_2)}')
			elif choice == '2':
				number_1 = float(input('Enter first number: '))
				number_2 = float(input('Enter second number: '))
				print(f'Result: {self.subtract(number_1, number_2)}')
			elif choice == '3':
				number_1 = float(input('Enter first number: '))
				number_2 = float(input('Enter second number: '))
				print(f'Result: {self.multiply(number_1, number_2)}')
			elif choice == '4':
				number_1 = float(input('Enter first number: '))
				number_2 = float(input('Enter second number: '))
				print(f'Result: {self.divide(number_1, number_2)}')
			elif choice == '5':
				num = float(input('Enter the number: '))
				print(f'Result: {self.find_square_root(num)}')
			elif choice == '6':
				num = int(input('Enter the number: '))
				print(f'Result: {self.find_factorial(num)}')
			elif choice == '7':
				base = float(input('Enter the base: '))
				exponent = int(input('Enter the exponent: '))
				print(f'Result: {self.find_power(base, exponent)}')
			elif choice == '8':
				principal = int(input('Enter the principal amount: '))
				rate = float(input('Enter the interest rate (in %): '))
				time = float(input('Enter the number of years: '))
				result = self.calculate_simple_interest(principal, rate, time)
				print(f'Result: {result:.2f} Rs')
			elif choice == '9':
				principal = int(input('Enter the principal amount: '))
				rate = float(input('Enter the interest rate (in %): '))/100
				time = float(input('Enter the number of years: '))
				period = int(input('Enter the period: '))
				result = self.calculate_compound_interest(principal, rate, time, period)
				print(f'Result: {result:.2f} Rs')
			elif choice == '10':
				radicand = float(input('Enter the radicand: '))
				index = int(input('Enter the index: '))
				result = self.find_n_th_root(radicand, index)
				print(f'Result: {result}')
			elif choice == '11':
				base = int(input('Enter the base: '))
				argument = int(input('Enter the argument: '))
				result = self.compute_log_base_a_b(base, argument, num_decimal = 6)
				print(f'Result: {result}')
			elif choice == '12':
				degree = float(input('Enter the degree: '))
				terms = int(input('Enter how many terms you need: '))
				result = self.calculate_sine(degree, terms)
				print(f'Result: {result:.5f}')

			
			

if __name__ == '__main__':
	calc = AdvancedCalculator()
	calc.runOperations()
>>>>>>> origin/main
	