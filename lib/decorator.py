def check_working_hours(func):
    def wrapper(time):
        if 9 <= time <= 17:
            return func(time)
        else:
            print("Outside working hours")
    return wrapper


@check_working_hours
def sweep_floors(time):
    print("Sweeping the floors...")


@check_working_hours
def wash_dishes(time):
    print("Washing the dishes...")


@check_working_hours
def chop_vegetables(time):
    print("Chopping the vegetables...")


sweep_floors(10)      # Works
wash_dishes(18)       # Outside working hours
chop_vegetables(12)     