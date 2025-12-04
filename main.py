from calendar import Calendar


def validateInputYesNo(_inputPrompt: str, _failResponse: str = "Unsupported Input", _possibleCorrectValues: tuple = ("y", "n", "yes", "no", "0", "1", "true", "false")):
    while True:
        inputVal = input(_inputPrompt)
        if inputVal.lower() in _possibleCorrectValues:
            return inputVal
        else:
            print(_failResponse)

def validateInputDate(_inputPrompt: str, _alternatePossibleCorrectValues: tuple = ("ohNO!I hope nobody finds this SECRET!"), _failResponse: str = "Unsupported Input"):
    while True:
        inputVal = input(_inputPrompt).lower()
        if len(inputVal) > 0 or inputVal in _alternatePossibleCorrectValues:
            if inputVal in _alternatePossibleCorrectValues:
                return inputVal
            try:
                int(inputVal[:4])
                int(inputVal[5:7])
                int(inputVal[8:10])
                inputVal = inputVal[:4] + "-" + inputVal[5:7] + "-" + inputVal[8:]
                return inputVal
            except ValueError:
                print(_failResponse)
        else:
            print(_failResponse)

def validateInputInt(_inputPrompt: str, _failResponse: str = "Unsupported Input"):
    while True:
        try:
            inputVal = int(input(_inputPrompt))
            if inputVal > 0:
                return inputVal
        except:
            print(_failResponse)

def validateInputString(_inputPrompt: str, _possibleCorrectValues: tuple, _failResponse: str = "Unsupported Input"):
    while True:
        inputVal = input(_inputPrompt)
        if inputVal.lower() in _possibleCorrectValues:
            return inputVal
        else:
            print(_failResponse)

def main():
    #Get the users data for their schedule
    startDate = validateInputDate("Please input the start date (yyyy-mm-dd): ")
    endDate = validateInputDate("Please input the end date (yyyy-mm-dd) or if you don't have one/don't know, press enter: ", (""))
    #if don't know
    numberOfRepitions = 0
    if endDate == "":
        numberOfRepitions = validateInputInt("How many times would you like this event to repeat: ")
    timeBetweenEvents = "" # daily = "daily", monthly = "monthly", yearly = "yearly"
    timeBetweenEvents = validateInputString("Is your event daily (ex: 1 day, 2 days, 9 days), weekly, monthly, or yearly: ", ("daily", "weekly", "monthly", "yearly", "d", "w", "m", "y"))
    wantsDayCounter = validateInputYesNo("Would you like to have the day counter(y/n): ")
    wantsWeekDay = validateInputYesNo("Would you like to have the weekday(y/n): ")

    #after all the inputs
    if endDate != "":
        cal = Calendar(startDate, "2025-12-26")
    else:




    bookOfMormonDescriptions = [
  "1 Nephi 1-3", "1 Nephi 4-7", "1 Nephi 8-10", "1 Nephi 11-13", "1 Nephi 14-15",
  "1 Nephi 16-17", "1 Nephi 18-19", "1 Nephi 20-22", "2 Nephi 1", "2 Nephi 2-3",
  "2 Nephi 4-5", "2 Nephi 6-7", "2 Nephi 8-9", "2 Nephi 10", "2 Nephi 11-15",
  "2 Nephi 16-20", "2 Nephi 21-25", "2 Nephi 26", "2 Nephi 27-28", "2 Nephi 29-33",
  "Jacob 1-2", "Jacob 3-5", "Jacob 6-7", "Enos Jarom Omni", "Words of Mormon",
  "Mosiah 1-2", "Mosiah 3-4", "Mosiah 5-8", "Mosiah 9-11", "Mosiah 12-14",
  "Mosiah 15-17", "Mosiah 18-20", "Mosiah 21-23", "Mosiah 24-26", "Mosiah 27-29",
  "Alma 1", "Alma 2-4", "Alma 5", "Alma 6-8", "Alma 9-10", "Alma 11-12",
  "Alma 13-14", "Alma 15-17", "Alma 18-19", "Alma 20-22", "Alma 23-24",
  "Alma 25-27", "Alma 28-30", "Alma 31", "Alma 32-34", "Alma 35-36",
  "Alma 37-39", "Alma 40-42", "Alma 43", "Alma 44-46", "Alma 47-48",
  "Alma 49-50", "Alma 51-52", "Alma 53-55", "Alma 56-57", "Alma 58-60",
  "Alma 61-63", "Helaman 1", "Helaman 2-4", "Helaman 5-6", "Helaman 7-9",
  "Helaman 10-13", "Helaman 14-16", "3 Nephi 1", "3 Nephi 2-3", "3 Nephi 4-6",
  "3 Nephi 7-9", "3 Nephi 10-12", "3 Nephi 13-15", "3 Nephi 16-18",
  "3 Nephi 19-21", "3 Nephi 22-26", "3 Nephi 27-30", "4 Nephi",
  "Mormon 1-3", "Mormon 4-6", "Mormon 7-9", "Ether 1-2", "Ether 3-6",
  "Ether 7-9", "Ether 10-12", "Ether 13-15", "Moroni 1-6", "Moroni 7-8", "Moroni 9-10"
]
    datesArray = cal.generateArray()
    for i in range(len(bookOfMormonDescriptions)):
        parsedDate = cal.parse_date(datesArray[i*2])
        dayOfTheWeek = cal.getDayOfTheWeek(datesArray[i*2])
        stringToPrint = (f"Day {i+1}: {dayOfTheWeek[1]} {parsedDate[1]}/{parsedDate[2]} = {bookOfMormonDescriptions[i]}")
        cal.events.append(stringToPrint)
        print(stringToPrint)


if __name__ == '__main__':
    main()