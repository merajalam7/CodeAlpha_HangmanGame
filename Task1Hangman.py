import random
import word_file
import hangman_stages
display_word = random.choice(word_file.words)
print (display_word)
guessed = ["_"] *len(display_word)
print(guessed)
attampts = 6
guessed_alpha =[]
print("Welcome To A HangMan Game")
print("Guessd The Word : ")
print(" " .join(guessed))

while attampts >0 and "_" in guessed :
     guess = input("Enter a letter : ").lower()
     if not guess.isalpha() or len(guess) !=1:
      print("Enter a only alphabet letter : ")
      continue
     if guess in guessed_alpha :
      print ("you've already guessed the number : ")
      continue
     guessed_alpha.append(guess)
     if guess in display_word :
        print("correct alphabet")

        for i in range(len(display_word)) :
             
            if display_word[i]==guess :
              guessed[i]=guess

     else:
      attampts -= 1
      print("wrong attempts ", attampts)

     print(" ".join(guessed))
     print(hangman_stages.stage[attampts])
if "_" not in guessed :
   print ("Congratulation You Win !")
   print("The word was ", display_word)     
else :
   print("better luck next time ") 
   print("The word was " , display_word)
