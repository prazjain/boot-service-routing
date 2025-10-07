
#### Setup  

This is a standalone rasa bot, that can give you latest stock prices for a company.

* Install Python, from www.python.org   
* Install Virtualenv  
`pip install virtualenv`  
* Create new dir for our chat bot  
`mkdir rasa-stock-bot`  
* Navigate to the dir  
`cd rasa-stock-bot`  
* Create a virtual environment in the dir  
`python -m virtualenv venv`  
* Activate the virtual env  
`source venv/bin/activate`  
* Install rasa  
`pip3 install rasa`  
* Install Beautiful soup  
`pip3 install bs4`  
* Initialize dir with sample rasa setup  
`rasa init`  
* Train the model using configured pipeline  
`rasa train nlu`  
* Test the model  
`rasa shell nlu`
* Run action server  
`rasa run actions`  
* Train model fully (everytime you delete model file, you need to run this command)
`rasa train`    
* Run in chat mode  
`rasa shell`  
* Run action server  
`rasa run actions`  

#### Demo from Code 
* Activate the virtual env  
`source venv/bin/activate`  
* Run rasa app (to accept request on web url)  
`rasa run --credentials ./credentials.yml --enable-api --model ./models --endpoints ./endpoints.yml`
* See test below 

#### Demo from Docker Container
* We will create one docker container for chatbot and another docker container for action server. And create a docker network (default type: bridge) to have them communicate with each other. The chatbot's endpoint yml points to action server using its docker container name.  
* (Optional) If you want to clean up docker images run below scripts  
`./reset_actions.sh && ./reset_chatbot.sh`  
* Run scripts below to reset and to start containers and follow logs (this contains commands from reset scripts)  
`./run_actions.sh`  
`./run_chatbot.sh`  

* Or run docker compose:  
`docker compose -f docker-compose.yml build` - to build image
`docker compose -f docker-compose.yml up` - to bring up model and action server containers
`docker compose -f docker-compose.yml down` - to remove containers  

* See test below  

#### Test
* Open postman and send POST request to url mentioned by rasa run command  
```
POST : http://localhost:5005/webhooks/rest/webhook
Content-Type : application/json

Message 1: 
Request Body:
{
  "sender": "test12", 
  "message": "Hi"
}
Message 2: 
Request Body:
{
  "sender": "test12", 
  "message": "how can you help"
}
Message 3: 
Request Body:
{
  "sender": "test12", 
  "message": "tell me stock prices"
}
Message 4: 
Request Body:
{
  "sender": "test12", 
  "message": "stock price for GOOG"
}
```  
For next message in conversation, update message and keep sender same.  
If you want to repeat same message, then use different sender id.  


##### Misc 

* Add lookup file for entities  
https://forum.rasa.com/t/rasa-2-lookup-table-file-syntax/36990  
https://github.com/RasaHQ/rasa-demo/blob/master/data/nlu/lookups/location.yml  
* Get Stock price for ticker  
https://towardsdatascience.com/scraping-the-aapl-stock-prices-using-python-431263c4b00c  

##### Download Data

* Greeting data  
https://stackoverflow.com/questions/51575924/list-of-greetings-phrases-in-english-for-nlp-task

* Finance data
https://datahub.io/core/nasdaq-listings
https://datahub.io/core/nasdaq-listings#resource-nasdaq-listings_zip
https://datahub.io/core/nyse-other-listings


Good example: 
https://github.com/RasaHQ/rasa/issues/5838

Cleanup company name nasdaq database  
Manually remove comma (,) and dot (.) from raw_nasdaq_nyse.csv  
Then run python script to remove common words  
Helpful for python regex substitute for stop words:
https://stackoverflow.com/questions/5658369/how-to-input-a-regex-in-string-replace  
https://www.w3schools.com/python/python_regex.asp  
