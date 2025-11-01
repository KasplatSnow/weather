#CS2520 Project
#Cameron Lee
from pip._vendor import requests
import tkinter as tk
from tkinter import *
from PIL import Image
from PIL import ImageTk
from datetime import datetime, timedelta

class Window:
    def __init__(self, root):
        self.color = "light blue"
        #defining root
        self.root = root
        self.root.geometry('1000x800')
        self.root.resizable(False, False)
        self.root.title("Weather Forecast")
        self.root.configure(bg = self.color)

        #creates canvas for user input
        self.canvas1 = tk.Canvas(root, width=400, height=100, highlightthickness=0,bg = self.color)
        self.canvas1.pack()
        self.entry1 = tk.Entry(root) 
        self.canvas1.create_window(50, 75, window = self.entry1)

        #creates canvas for weather icon
        self.canvas2 = tk.Canvas(root, width = 500, height = 500, highlightthickness = 0, bg = "white")
        self.canvas2.place(x = 50, y = 225)

        #enter button
        self.enterButton = tk.Button(root, text = "Enter", command = self.pullData)
        self.canvas1.create_window(150, 75, window = self.enterButton)

        #city label
        self.cityLabel = tk.Label(text = "Enter a City:", bg = self.color)
        self.cityLabel.place(x = 205, y = 65)

        #temperature label
        self.tempLabel= tk.Label(text="Temperature:", bg = self.color, justify=RIGHT)
        self.tempLabel.place(x = 700,y = 275)
        self.tempInfo = tk.Label(text=" ", bg = self.color, justify=RIGHT)
        self.tempInfo.place(x = 775,y = 275)

        #climate label
        self.climateLabel= tk.Label(text="Forecast:", bg = self.color,justify=RIGHT)
        self.climateLabel.place(x = 700,y = 375)
        self.climateInfo = tk.Label(text=" ", bg = self.color,justify=RIGHT)
        self.climateInfo.place(x = 775,y = 375)

        #wind speed label
        self.windLabel= tk.Label(text="Wind Speed:", bg = self.color,justify=RIGHT)
        self.windLabel.place(x = 700,y = 475)
        self.windInfo = tk.Label(text=" ", bg = self.color,justify=RIGHT)
        self.windInfo.place(x = 775,y = 475)

        #humidity label
        self.humidityLabel= tk.Label(text="Humidity:", bg = self.color, justify=RIGHT)
        self.humidityLabel.place(x = 700,y = 575)
        self.humidityInfo = tk.Label(text=" ", bg = self.color, justify=RIGHT)
        self.humidityInfo.place(x = 775,y = 575)

        #Dropdown menu options
        self.dateOptions = ["Today"]
        timeOptions = ["Now", "00:00:00", "03:00:00", "06:00:00", "09:00:00", "12:00:00", "15:00:00", "18:00:00", "21:00:00",]
       
        #calculates the possible forecast dates
        date = datetime.now()
        for i in range(5):
            dateFuture = date + timedelta(days=i+1)
            self.dateOptions.append(dateFuture.strftime("%A"))
        # datatype of menu text
        self.clicked = StringVar()
        # initial menu text
        self.clicked.set("Today")
        # Create Dropdown menu for dates
        self.drop = OptionMenu(root, self.clicked, *self.dateOptions)
        self.drop.place(x = 600, y = 60)

        #dropdown menu for times
        self.clickedTime = StringVar()
        self.clickedTime.set("Now")
        self.dropTime = OptionMenu(root , self.clickedTime , *timeOptions)
        self.dropTime.place(x = 750, y = 60)

        #Label for output of weather icons
        self.photo = Label(root, image = "")


    #functions for extracting the data
    def pullData(self):
        city = self.entry1.get()
        try:
            #Weather for current time now
            if self.clicked.get() == "Today" and self.clickedTime.get() == "Now":
                APIKey = "8410d732e0a639f6dea271e2f6e12ad7"
                baseURL = "http://api.openweathermap.org/data/2.5/weather?"
                URL = baseURL + "appid=" + APIKey + "&q=" + city + "&units=imperial"
                weatherData = requests.get(URL).json()

                print(weatherData)
                climate = weatherData["weather"][0]["description"]
                self.setClimate(climate)
                id = weatherData["weather"][0]["id"]
                self.setIcon(id)

                temp = weatherData["main"]["temp"]
                self.setTemp(temp)

                wind = weatherData["wind"]["speed"]
                self.setWind(wind)

                humidity = weatherData["main"]["humidity"]
                self.setHumidity(humidity)
            #Weather for available future forecast
            else:
                APIKey = "8410d732e0a639f6dea271e2f6e12ad7"
                baseURL = "http://api.openweathermap.org/data/2.5/forecast?"
                URL = baseURL + "appid=" + APIKey + "&q=" + city + "&units=imperial"
                weatherData = requests.get(URL).json()

                for i in range(len(self.dateOptions)):
                    if self.dateOptions[i] == self.clicked.get():
                        date = datetime.now() + timedelta(days = i)
                        date = str(date.date())
                dateAndTime = date + " " + self.clickedTime.get()
                validDate = False
                for i in range(len(weatherData["list"])):
                    if weatherData["list"][i]["dt_txt"] == dateAndTime:
                        validDate = True
                        climate = weatherData["list"][i]["weather"][0]["description"]
                        self.setClimate(climate)

                        id = weatherData["list"][i]["weather"][0]["id"]
                        self.setIcon(id)

                        temp = weatherData["list"][i]["main"]["temp"]
                        self.setTemp(temp)

                        wind = weatherData["list"][i]["wind"]["speed"]
                        self.setWind(wind)

                        humidity = weatherData["list"][i]["main"]["humidity"]
                        self.setHumidity(humidity)
                #If user asks for the weather at a time not in the predicted forecast or in previous time, outputs no data message
                if validDate == False:
                    self.setIcon(0)
        #invalid user input
        except:
            self.photo.config(image = "")
            self.photo.config(text = "Invalid City Name. Enter a Proper noun for a city name", bg = "white")
            self.photo.place(x = 50, y = 225)
    

    #displays climate information
    def setClimate(self,climate):        
        self.climateInfo.config(text = climate)
    #displays temperature information
    def setTemp(self, temp):
        self.tempInfo.config(text = str(temp) + " Fahrenheit")
    #dis
    # plays wind speed
    def setWind(self, wind):
        self.windInfo.config(text = str(wind) + " MPH")
    #displays humidity
    def setHumidity(self, humidity):
        self.humidityInfo.config(text = str(humidity) + "%")
    #displays the weather icon
    def setIcon(self, id):
        validDate = True

        #determines the type of conditions
        if id >= 200 and id <= 232:
            img = Image.open("weatherIcons\\weatherThunder.jpg")
        elif id >= 500 and id <= 531:
            img = Image.open("weatherIcons\\weatherRain.jpg")
        elif id >= 600 and id <= 622:
            img = Image.open("weatherIcons\\weatherSnow.jpg")
        elif id == 801 or id == 802:
            img = Image.open("weatherIcons\\weatherPartlyCloudy.jpg")
        elif id == 803 or id == 804:
            img = Image.open("weatherIcons\\weatherCloudy.jpg")
        elif id == 800:
            img = Image.open("weatherIcons\\weatherSunny.jpg")
        else:
            validDate = False

        if validDate:
            #scales image
            width, height = 500, 500
            img = img.resize((width,height))
            img =  ImageTk.PhotoImage(img)
            #turns img into a Label
            self.photo.config(image = img)
            #hold photo information
            self.photo.image = img
            self.photo.place(x = 50, y = 225)
        #If no available data for this time
        else:
            self.photo.config(image = "")
            self.photo.config(text = "Forecast not available for this date and time", bg = "white")
            self.photo.place(x = 50, y = 225)

#defines root as tkinter
#sets window
root = tk.Tk()
app = Window(root)
root.mainloop()