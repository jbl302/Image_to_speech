import cv2 as cv # for loading images, stream
import asyncio
import time

object_message = {
  "chair":"Hey their chair",
  "laptop":"How are you laptop",
  "Bottle":"Aye Aye bottle",
  "Book":"Hi Booky",
  "Keyboard":"Take it easy keyboard",
  "Mouse" : "Should i call the cats mousy",
  "Smartphone":"Hey hey smart ass",
  "Cup": "Hothon se chu lo tum",
  "Dining Table":"I will eat on you dinu"
}

async def stream_output(): # this is for perceptive streaming effect
  play_message = ['Playing' ,'video', 'sit', 'tight','.','.','.']
  for word in play_message:
    print(word,end=" ",flush=True)
    await asyncio.sleep(1) # not like time.sleep
    
    
async def load_image_video():
  cap = await asyncio.to_thread(cv.VideoCapture, 0)
  
  if  not cap.isOpened():
    print("Camera not accessable")
    exit()
    
  while True:
    
    ret, frame = cap.read() # ret 1 if frame is read, frame contains the numpy array for the image
    
    if ret:
      cv.imshow("live webcam feed", frame)
      if cv.waitKey(1) & 0xFF == ord("q"):
        break
      
    else:
      print("No frames grabbed")
      break
    
    await asyncio.sleep(0)
  cap.release()
  cv.destroyAllWindows()
  


async def main():
  # stream_task =  asyncio.create_task(stream_output())
  # await stream_task
  
 await asyncio.gather(
        stream_output(),
        load_image_video(),
        )
       
        
  
asyncio.run(main())
      
    
  