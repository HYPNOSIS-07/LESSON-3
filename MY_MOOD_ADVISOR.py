name = input("Enter Your name:")
mood = input("How are you feeling today? (Enter: happy, sad, angry, excited, tired):")
energy = int(input("How is your energy level? (Enter your energy level from 1-10):"))
 
if energy <3:
    print("Alert: Your energy level is low. Consider taking a break or getting some rest.")  

if energy >=5:
        print("You have enough energy to engage in activities you enjoy. Consider doing something fun or relaxing to boost your mood.")
else:
        print("You seem to be feeling a bit drained. Try to do something that brings you joy.")   
          
if mood == "happy":
        advice = "That's great to hear! Keep up the positive vibes and continue doing things that make you happy."
elif mood == "sad":
        advice = "I'm sorry to hear that. Remember, it's okay to feel sad sometimes. Consider talking to a friend or doing something you enjoy to lift your spirits."
elif mood == "angry":
        advice = "It's normal to feel angry at times. Try to take deep breaths, go for a walk, or find a healthy outlet for your emotions."
elif mood == "excited":
        advice = "That's wonderful! Use your excitement to fuel your creativity and accomplish something great today!"
elif mood == "tired":
        advice = "It sounds like you might need some rest. Consider taking a nap or going to bed early tonight to recharge your energy."
elif mood == "stressed":
        advice = "Stress can be overwhelming. Try to take a moment for yourself, practice deep breathing, or engage in a relaxing activity to help manage your stress levels."
elif mood == "other":
        advice = "It's okay to have a mix of emotions. Take care of yourself and do what feels right for you today."
else:
        advice = "Every mood is valid. Take care of yourself and do what feels best for you today." 
        

        import datetime 

        today = datetime.datetime.now() 
        
print("/n===============================")
print("DAILY MOOD ADVISOR REPORT")
print("================================")
print("Name: ", name)
print("Mood: ", mood)
print("Date And Time: ",today)
print("Advice: ", advice)
print("================================")