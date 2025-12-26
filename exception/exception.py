while True:
    try:
        n = int(input("Please enter an integer: "))
        m = int(input("Please enter an integer: "))
        z = n/m
        break
    # except ZeroDivisionError:
    except Exception as e:
        print(e)
    except IOError:
        print("Not an integer! Please again 123")
    except ValueError:
        print("Not an integer! Please again 456")
    finally:
        print("You successfully entered an integer!")