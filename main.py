
from drafter import *
from dataclasses import dataclass


# Represents an individual car.
@dataclass
class Car:
    make: str
    model: str
    year: int
    region: str
    transmission: str


# Stores all cars and the user's filter selections.
@dataclass
class State:
    cars: list[Car]
    regions: list[str]
    year_min: int
    year_max: int
    transmission: str
    make: str
    model: str
    year_min_text: str
    year_max_text: str
    error_message: str


def create_cars() -> list[Car]:
    """Create and return the database of pre-2000 project cars."""

    return [
        # American cars
        Car("Ford", "Mustang", 1965, "American", "Manual"),
        Car("Chevrolet", "Camaro", 1969, "American", "Manual"),
        Car("Dodge", "Charger", 1968, "American", "Automatic"),
        Car("Pontiac", "Firebird", 1977, "American", "Manual"),
        Car("Chevrolet", "Corvette", 1990, "American", "Manual"),
        Car("Ford", "Mustang Foxbody", 1987, "American", "Manual"),
        Car("Chevrolet", "Chevelle SS", 1970, "American", "Manual"),
        Car("Chevrolet", "Nova", 1972, "American", "Automatic"),
        Car("Dodge", "Challenger", 1970, "American", "Manual"),
        Car("Pontiac", "GTO", 1967, "American", "Manual"),
        Car("Buick", "Grand National", 1987, "American", "Automatic"),
        Car("Chevrolet", "Impala", 1964, "American", "Automatic"),

        # Japanese (JDM) cars
        Car("Nissan", "Skyline GT-R", 1995, "JDM", "Manual"),
        Car("Toyota", "Supra", 1994, "JDM", "Manual"),
        Car("Mazda", "RX-7", 1993, "JDM", "Manual"),
        Car("Honda", "NSX", 1991, "JDM", "Manual"),
        Car("Mitsubishi", "3000GT", 1991, "JDM", "Manual"),
        Car("Subaru", "Impreza WRX", 1998, "JDM", "Manual"),
        Car("Nissan", "240SX", 1995, "JDM", "Manual"),
        Car("Nissan", "300ZX", 1992, "JDM", "Manual"),
        Car("Nissan", "Silvia S14", 1996, "JDM", "Manual"),
        Car("Toyota", "AE86 Corolla", 1985, "JDM", "Manual"),
        Car("Toyota", "MR2", 1991, "JDM", "Manual"),
        Car("Toyota", "Celica GT-Four", 1994, "JDM", "Manual"),
        Car("Mazda", "Miata MX-5", 1994, "JDM", "Manual"),
        Car("Mazda", "RX-3", 1975, "JDM", "Manual"),
        Car("Honda", "Civic EG", 1993, "JDM", "Manual"),
        Car("Honda", "Integra Type R", 1997, "JDM", "Manual"),
        Car("Mitsubishi", "Lancer Evolution V", 1998, "JDM", "Manual"),
        Car("Subaru", "Legacy GT", 1996, "JDM", "Manual"),
        Car("Toyota", "Camry", 1998, "JDM", "Automatic"),

        # Korean (KDM) cars
        Car("Hyundai", "Scoupe", 1995, "KDM", "Manual"),
        Car("Kia", "Sephia", 1996, "KDM", "Automatic"),
        Car("Hyundai", "Tiburon", 1998, "KDM", "Manual"),
        Car("Hyundai", "Excel", 1994, "KDM", "Manual"),
        Car("Daewoo", "Lanos", 1999, "KDM", "Manual"),

        # German cars
        Car("BMW", "M3", 1995, "German", "Manual"),
        Car("Porsche", "911", 1997, "German", "Manual"),
        Car("Mercedes-Benz", "190E", 1991, "German", "Automatic"),
        Car("Volkswagen", "Golf GTI", 1998, "German", "Manual"),
        Car("Audi", "S4", 1992, "German", "Manual"),
        Car("BMW", "E30 325i", 1989, "German", "Manual"),
        Car("BMW", "E36 328i", 1997, "German", "Manual"),
        Car("BMW", "E46 330i", 1999, "German", "Manual"),
        Car("Porsche", "944", 1986, "German", "Manual"),
        Car("Porsche", "928", 1987, "German", "Automatic"),
        Car("Volkswagen", "Corrado VR6", 1995, "German", "Manual"),
        Car("Audi", "Quattro", 1985, "German", "Manual"),

        # Other European cars
        Car("Volvo", "850", 1995, "European", "Automatic"),
        Car("Peugeot", "205 GTI", 1988, "European", "Manual"),
        Car("Alfa Romeo", "Spider", 1990, "European", "Manual"),
        Car("Lotus", "Elise", 1996, "European", "Manual"),
        Car("Jaguar", "XJ-S", 1989, "European", "Automatic"),
        Car("Peugeot", "306 GTI", 1998, "European", "Manual"),
        Car("Renault", "Clio Williams", 1996, "European", "Manual"),
        Car("Fiat", "X1/9", 1978, "European", "Manual"),
        Car("Alfa Romeo", "GTV", 1998, "European", "Manual"),
        Car("Lotus", "Esprit", 1993, "European", "Manual"),
    ]


@route
def index(state: State) -> Page:
    """Display the homepage and introduce the Project Car Finder."""

    return Page(state, [
        Header("Project Car Finder"),
        "Find your next classic project car!",
        "",
        "Use this website to find a project car based on:",
        "- Region of origin",
        "- Year range",
        "- Transmission style",
        "- Manufacturer",
        "- Model",
        "",
        "All cars in this database are from before 2000.",
        "",
        Button("Start Finding Cars", "region_page")
    ])


@route
def region_page(state: State) -> Page:
    """Display checkboxes for selecting one or more car regions."""

    return Page(state, [
        Header("Step 1: Choose a Region"),
        "Where would you like your project car to originate?",
        "You can select multiple regions.",
        "",
        RelatedCheckBox(
            "regions", "American", "American" in state.regions
        ),
        " American",
        RelatedCheckBox(
            "regions", "JDM", "JDM" in state.regions
        ),
        " Japanese Domestic Market (JDM)",
        RelatedCheckBox(
            "regions", "KDM", "KDM" in state.regions
        ),
        " Korean Domestic Market (KDM)",
        RelatedCheckBox(
            "regions", "German", "German" in state.regions
        ),
        " German",
        RelatedCheckBox(
            "regions", "European", "European" in state.regions
        ),
        " Other European",
        "",
        Button("Next: Choose a Year", "save_regions")
    ])


@route
def save_regions(state: State, regions: list[str]) -> Page:
    """Save the selected regions and continue to the year page."""

    state.regions = regions
    return year_page(state)


@route
def year_page(state: State) -> Page:
    """Display textboxes for selecting the minimum and maximum years."""

    return Page(state, [
        Header("Step 2: Choose a Year Range"),
        "What year range are you interested in?",
        "Enter a year between 1900 and 1999.",
        "",
        "Earliest year:",
        TextBox("year_min", state.year_min_text),
        "",
        "Latest year:",
        TextBox("year_max", state.year_max_text),
        "",
        Button("Next: Choose Transmission", "validate_years")
    ])


@route
def validate_years(state: State,
                   year_min: str,
                   year_max: str) -> Page:
    """Check year inputs and display an error page if they are invalid."""

    state.year_min_text = year_min
    state.year_max_text = year_max
'''try and except are exception handling keywords, making sure there are no code-breaking errors
from textbox inputs.'''
    try:
        minimum = int(year_min.strip())
        maximum = int(year_max.strip())

    except ValueError:
        state.error_message = (
            "Invalid input! Please enter whole numbers for both years."
        )
        return error_page(state)

    if minimum < 1900 or maximum > 1999:
        state.error_message = (
            "Years must be between 1900 and 1999."
        )
        return error_page(state)

    if minimum > maximum:
        state.error_message = (
            "The earliest year cannot be greater than the latest year."
        )
        return error_page(state)

    state.year_min = minimum
    state.year_max = maximum

    return transmission_page(state)


@route
def error_page(state: State) -> Page:
    """Show the input error and provide a way back to year selection."""

    return Page(state, [
        Header("Invalid Year Selection!"),
        state.error_message,
        "",
        "Please correct your entries and try again.",
        "",
        Button("Return to Year Selection", "year_page")
    ])


@route
def transmission_page(state: State) -> Page:
    """Display a dropdown for choosing a transmission style."""

    return Page(state, [
        Header("Step 3: Choose a Transmission"),
        "Which transmission style do you prefer?",
        "",
        SelectBox(
            "transmission",
            ["Any", "Manual", "Automatic"],
            state.transmission
        ),
        "",
        Button("Next: Choose a Make", "make_page")
    ])


@route
def make_page(state: State, transmission: str) -> Page:
    """Save the transmission and ask for a preferred manufacturer."""

    state.transmission = transmission

    return Page(state, [
        Header("Step 4: Choose a Manufacturer"),
        "Do you have a preferred car manufacturer?",
        "",
        "Examples: Toyota, Ford, BMW, Nissan, Honda.",
        "Leave blank if you have no preference.",
        "",
        TextBox("make", state.make),
        "",
        Button("Next: Choose a Model", "model_page")
    ])


@route
def model_page(state: State, make: str) -> Page:
    """Save the manufacturer and ask for a preferred car model."""

    state.make = make

    return Page(state, [
        Header("Step 5: Choose a Model"),
        "Are you looking for a particular car model?",
        "",
        "Examples: Supra, Mustang, Skyline GT-R, RX-7.",
        "Leave blank if you have no preference.",
        "",
        TextBox("model", state.model),
        "",
        Button("Find My Project Car!", "results")
    ])


@route
def results(state: State, model: str) -> Page:
    """Filter the database and display cars matching all preferences."""

    state.model = model

    matching_cars = []

    for car in state.cars:

        region_matches = (
            len(state.regions) == 0
            or car.region in state.regions
        )

        year_matches = (
            state.year_min <= car.year <= state.year_max
        )

        transmission_matches = (
            state.transmission == "Any"
            or car.transmission == state.transmission
        )

        make_matches = (
            state.make.strip() == ""
            or state.make.lower() in car.make.lower()
        )

        model_matches = (
            state.model.strip() == ""
            or state.model.lower() in car.model.lower()
        )

        if (region_matches and year_matches
                and transmission_matches
                and make_matches and model_matches):
            matching_cars.append(car)

    # Sort matching cars by year, then manufacturer. 
    #Lambda creates temporary sorting key to help sorting
    matching_cars.sort(key=lambda car: (car.year, car.make))

    if len(matching_cars) == 0:
        return Page(state, [
            Header("No Matching Cars Found"),
            "Unfortunately, no cars matched your preferences.",
            "",
            "Try expanding your year range or removing "
            "your make or model preference.",
            "",
            Button("Change Preferences", "region_page"),
            Button("Start Over", "--reset")
        ])

    car_results = []

    for car in matching_cars:
        car_results.append(
            car.make + " " + car.model
            + " | Year: " + str(car.year)
            + " | Region: " + car.region
            + " | Transmission: " + car.transmission
        )

    return Page(state, [
        Header("Your Project Car Results!"),
        "We found " + str(len(matching_cars))
        + " matching cars!",
        "",
        BulletedList(car_results),
        "",
        Button("Change Preferences", "region_page"),
        Button("Start Over", "--reset")
    ])


# Start the website with its initial state.
start_server(State(
    cars=create_cars(),
    regions=[],
    year_min=1900,
    year_max=1999,
    transmission="Any",
    make="",
    model="",
    year_min_text="1900",
    year_max_text="1999",
    error_message=""
))
