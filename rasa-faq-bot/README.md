
#### Setup  

This is a standalone rasa bot, that can give you latest stock prices for a company.

* Install Python, from www.python.org   
* Install Virtualenv  
`pip install virtualenv`  
* Create new dir for our chat bot  
`mkdir rasa-faq-bot`  
* Navigate to the dir  
`cd rasa-faq-bot`  
* Create a virtual environment in the dir  
`python -m virtualenv venv`  
* Activate the virtual env  
`source venv/bin/activate`  
* Install rasa  
`pip install rasa`  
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
  "message": "help"
}
```  
For next message in conversation, update message and keep sender same.  
If you want to repeat same message, then use different sender id.  

