import json
from enum import Enum
from Logger import logger
from app.models import agent


def getUser(phone: str) -> agent:
    agentUser, created = agent.objects.get_or_create(phone=phone)
    return agentUser

# def addUserQuestion(question: str, userId: str, isInteraction: bool = False, isAudio:bool = False) -> UserQuestion:
#     user: agentUser = agent.objects.filter(id=userId).first()
#     if user:
#         userQuestion = UserQuestion()
#         userQuestion.user_id = userId
#         userQuestion.question = question
#         userQuestion.language = user.language
#         userQuestion.is_interaction = int(isInteraction)
#         userQuestion.is_from_audio = int(isAudio)
#         userQuestion.save()
#         return userQuestion
#     logger.warning(f"Attempt to add a question to a none existing user {userId}")


# def addQuestionResponse(question_id: int, response: str, englishResponse: str, cost: float) -> QuestionResponse:
#     question: UserQuestion = UserQuestion.objects.filter(id=question_id).first()
#     if question:
#         questionResponse = QuestionResponse()
#         questionResponse.language = question.language
#         questionResponse.english_response = englishResponse
#         questionResponse.language_response = response
#         questionResponse.save()
#
#         # Linking response to the question
#         question.response = questionResponse
#         question.cost = cost
#         question.save()
#
#         # Update user total cost
#         user = question.user
#         user.accumulated_cost = (user.accumulated_cost or 0) + cost
#         user.save()
#
#         # Update country total cost
#         country = user.country_code
#         country.accumulated_cost = (user.country_code.accumulated_cost or 0) + cost
#         country.save()
#
#         return questionResponse
#     logger.warning(f"Attempt to add a response to a none existing question")