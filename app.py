from flask import Flask, render_template, request, jsonify, redirect
import cv2
from one_video_manager.Print import Print
import os
from flask import Flask, request, jsonify, send_file
from PIL import Image, ImageOps
from io import BytesIO
import cv2
import numpy as np
import io


"""לעשות progress"""
"""העלאת תמונה בclick על מקום התמונה"""
"""להשלים את הכפתורים"""
"""ללמוד את הצבעים בהעלאת האתר"""
"""להיות על מקורי בהתחלה"""

THEFILTERS = {'filter1' : {}, 'filter2' : {}, 'filter3': {}}


def convertBgrToLab(bgr):
      one = np.asarray([[bgr]], dtype=np.uint8)
      labOnGraph = cv2.cvtColor(one, cv2.COLOR_BGR2LAB)
      return labOnGraph.tolist()[0][0]

def fillDicts():
      count = 0
      for b in range(255):
            for g in range(255):
                  for r in range(255):
                        bgr = (b , g , r)
                        if count % 100000 == 0:
                              print(count , 'from' , 255 ** 3)
                        count += 1
                        #(((lab[y][x][0] ** 1.3 - sum(arrayPixels[y][x])) **  1.2 - sum(arrayPixels[y][x])))
                        #(lab[y][x][0] ** 1.4 - sum(arrayPixels[y][x]) ** 1.12 ) ** 1.3 - sum(arrayPixels[y][x]) ** 1.15
                        #(lab[y][x][0] ** 1.5 - sum(arrayPixels[y][x]) ** 1.22) ** 1.2 - sum(arrayPixels[y][x])
                        lab = convertBgrToLab(bgr)
                        THEFILTERS['filter1'][bgr] = (((lab[0] ** 1.3 - sum(bgr)) **  1.2 - sum(bgr)))
                        THEFILTERS['filter2'][bgr] = (lab[0] ** 1.4 - sum(bgr) ** 1.12 ) ** 1.3 - sum(bgr) ** 1.15
                        THEFILTERS['filter3'][bgr] = (lab[0] ** 1.5 - sum(bgr) ** 1.22) ** 1.2 - sum(bgr)

"""cv2.circle(theFrame, (int(x), int(y)), radius=1,
                                                          color=(0
                                                                 , 0 ,
                                                                 (((lab[y][x][0] ** 1.3 - sum(arrayPixels[y][x])) **  1.2 - sum(arrayPixels[y][x])))), thickness=-1)
                       
                              cv2.circle(theFrame, (int(x), int(y)), radius=1,
                                                                      color=(0
                                                                             , 0 ,
                                                                             (lab[y][x][0] ** 1.4 - sum(arrayPixels[y][x]) ** 1.12 ) ** 1.3 - sum(arrayPixels[y][x]) ** 1.15), thickness=-1)
                        elif num == 3:
                              cv2.circle(theFrame, (int(x), int(y)), radius=1,
                              color=(0
                              , 0
                              ,(lab[y][x][0] ** 1.5 - sum(arrayPixels[y][x]) ** 1.22) ** 1.2 - sum(arrayPixels[y][x])), thickness=-1)
                              
                        elif num == 4:
                              cv2.circle(theFrame, (int(x), int(y)), radius=1,
                              color=(0
                              , 0 ,
                              lab[y][x][0] ** 1.2 - sum(arrayPixels[y][x]) * 0.7), thickness=-1)
                        elif num == 5:
                              cv2.circle(theFrame, (int(x), int(y)), radius=1,
                              color=(0
                              , 0 ,
                              (lab[y][x][0] ** 1.1 - sum(arrayPixels[y][x]) ** 0.2)), thickness=-1)
"""

      
def getTheFilter1(num , image):
      h , w , _ = image.shape
      image = cv2.resize(image , (int(w / 5) , int(h / 5) ))
      arrayPixels = image.tolist()
      lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)
      theFrame = image.copy()
      for y in range(len(arrayPixels)):
            for x in range(len(arrayPixels[y])):
                   
                  cv2.circle(theFrame, (int(x), int(y)), radius=1,
                                                          color=(0
                                                                 , 0 ,
                                                                 (((lab[y][x][0] ** 1.3 - sum(arrayPixels[y][x])) **  1.2 - sum(arrayPixels[y][x])))), thickness=-1)
      return theFrame





def getTheFilter2(num , image):
      h , w , _ = image.shape
      image = cv2.resize(image , (int(w / 5) , int(h / 5) ))
      arrayPixels = image.tolist()
      lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)
      theFrame = image.copy()
      for y in range(len(arrayPixels)):
            for x in range(len(arrayPixels[y])):
                  
                  cv2.circle(theFrame, (int(x), int(y)), radius=1,
                                                                                        color=(0
                                                                                               , 0 ,
                                                                                               (lab[y][x][0] ** 1.4 - sum(arrayPixels[y][x]) ** 1.12 ) ** 1.3 - sum(arrayPixels[y][x]) ** 1.15), thickness=-1)
      return theFrame



def getTheFilter3(num , image):
      
      h , w , _ = image.shape
      image = cv2.resize(image , (int(w / 5) , int(h / 5) ))
      arrayPixels = image.tolist()
      lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)
      theFrame = image.copy()
      for y in range(len(arrayPixels)):
            for x in range(len(arrayPixels[y])):
                  
                         cv2.circle(theFrame, (int(x), int(y)), radius=1,
                              color=(0
                              , 0
                              ,(lab[y][x][0] ** 1.5 - sum(arrayPixels[y][x]) ** 1.22) ** 1.2 - sum(arrayPixels[y][x])), thickness=-1)
                         
                         """try:
                              cv2.circle(theFrame, (int(x), int(y)), radius=1,
                              color=(0
                              , 0
                              , int(lab[y][x][0])), thickness=-1)
                         except Exception as e:
                              print(e)"""
      return theFrame



def getTheFilter4(num , image):
      
      h , w , _ = image.shape
      image = cv2.resize(image , (int(w / 5) , int(h / 5) ))
      arrayPixels = image.tolist()
      lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)
      theFrame = image.copy()
      for y in range(len(arrayPixels)):
            for x in range(len(arrayPixels[y])):
                  
                          
                      
                              cv2.circle(theFrame, (int(x), int(y)), radius=1,
                              color=(0
                              , 0 ,
                              lab[y][x][0] ** 1.2 - sum(arrayPixels[y][x]) * 0.7), thickness=-1)
                        
      return theFrame



def getTheFilter5(num , image):
      
      h , w , _ = image.shape
      image = cv2.resize(image , (int(w / 5) , int(h / 5) ))
      arrayPixels = image.tolist()
      lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)
      theFrame = image.copy()
      for y in range(len(arrayPixels)):
            for x in range(len(arrayPixels[y])):
                  
                  cv2.circle(theFrame, (int(x), int(y)), radius=1,
                                                color=(0
                                                , 0 ,
                                                (lab[y][x][0] ** 1.1 - sum(arrayPixels[y][x]) ** 0.2)), thickness=-1)
                  
      return theFrame



def getTheFilter11(num , image):
      
      h , w , _ = image.shape
      image = cv2.resize(image , (int(w / 5) , int(h / 5) ))
      arrayPixels = image.tolist()
      lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)
      theFrame = image.copy()
      for y in range(len(arrayPixels)):
            for x in range(len(arrayPixels[y])):
                  
                  try:
                        if num == 1:
                             cv2.circle(theFrame, (int(x), int(y)), radius=1,
                                                          color=(0
                                                                 , 0 ,
                                                                 (((lab[y][x][0] ** 1.3 - sum(arrayPixels[y][x])) **  1.2 - sum(arrayPixels[y][x])))), thickness=-1)
                        elif num == 2:
                              cv2.circle(theFrame, (int(x), int(y)), radius=1,
                                                                      color=(0
                                                                             , 0 ,
                                                                             (lab[y][x][0] ** 1.4 - sum(arrayPixels[y][x]) ** 1.12 ) ** 1.3 - sum(arrayPixels[y][x]) ** 1.15), thickness=-1)
                        elif num == 3:
                              cv2.circle(theFrame, (int(x), int(y)), radius=1,
                              color=(0
                              , 0
                              ,(lab[y][x][0] ** 1.5 - sum(arrayPixels[y][x]) ** 1.22) ** 1.2 - sum(arrayPixels[y][x])), thickness=-1)
                              
                        elif num == 4:
                              cv2.circle(theFrame, (int(x), int(y)), radius=1,
                              color=(0
                              , 0 ,
                              lab[y][x][0] ** 1.2 - sum(arrayPixels[y][x]) * 0.7), thickness=-1)
                        elif num == 5:
                              cv2.circle(theFrame, (int(x), int(y)), radius=1,
                              color=(0
                              , 0 ,
                              (lab[y][x][0] ** 1.1 - sum(arrayPixels[y][x]) ** 0.2)), thickness=-1)
                  except Exception as e:
                        pass
      return theFrame



def getTheFilter11(num , image):
      
      h , w , _ = image.shape
      image = cv2.resize(image , (int(w / 5) , int(h / 5) ))
      arrayPixels = image.tolist()
      lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)
      theFrame = image.copy()
      for y in range(len(arrayPixels)):
            for x in range(len(arrayPixels[y])):
                  
                  try:
                        if num == 1:
                             cv2.circle(theFrame, (int(x), int(y)), radius=1,
                                                          color=(0
                                                                 , 0 ,
                                                                 (((lab[y][x][0] ** 1.3 - sum(arrayPixels[y][x])) **  1.2 - sum(arrayPixels[y][x])))), thickness=-1)
                        elif num == 2:
                              cv2.circle(theFrame, (int(x), int(y)), radius=1,
                                                                      color=(0
                                                                             , 0 ,
                                                                             (lab[y][x][0] ** 1.4 - sum(arrayPixels[y][x]) ** 1.12 ) ** 1.3 - sum(arrayPixels[y][x]) ** 1.15), thickness=-1)
                        elif num == 3:
                              cv2.circle(theFrame, (int(x), int(y)), radius=1,
                              color=(0
                              , 0
                              ,(lab[y][x][0] ** 1.5 - sum(arrayPixels[y][x]) ** 1.22) ** 1.2 - sum(arrayPixels[y][x])), thickness=-1)
                              
                        elif num == 4:
                              cv2.circle(theFrame, (int(x), int(y)), radius=1,
                              color=(0
                              , 0 ,
                              lab[y][x][0] ** 1.2 - sum(arrayPixels[y][x]) * 0.7), thickness=-1)
                        elif num == 5:
                              cv2.circle(theFrame, (int(x), int(y)), radius=1,
                              color=(0
                              , 0 ,
                              (lab[y][x][0] ** 1.1 - sum(arrayPixels[y][x]) ** 0.2)), thickness=-1)
                  except Exception as e:
                        pass
      return theFrame
"""if num == 1:
                             cv2.circle(theFrame, (int(x), int(y)), radius=1,
                                                          color=(0
                                                                 , 0 ,
                                                                 THEFILTERS['filter1'][(arrayPixels[y][x][0] , arrayPixels[y][x][1] , (arrayPixels[y][x][2]))],), thickness=-1)
                        elif num == 2:
                              cv2.circle(theFrame, (int(x), int(y)), radius=1,
                                                                      color=(0
                                                                             , 0 ,
                                                                             THEFILTERS['filter2'][(arrayPixels[y][x][0] , arrayPixels[y][x][1] , (arrayPixels[y][x][2]))],), thickness=-1)
                        elif num == 3:
                              cv2.circle(theFrame, (int(x), int(y)), radius=1,
                                                                                                color=(0
                                                                                                      , 0
                                                                                                      ,THEFILTERS['filter3'][(arrayPixels[y][x][0] , arrayPixels[y][x][1] , (arrayPixels[y][x][2]))]), thickness=-1)
               """
"""  if num == 1:
                             cv2.circle(theFrame, (int(x), int(y)), radius=1,
                                                          color=((((lab[y][x][0] ** 1.3 - sum(arrayPixels[y][x])) **  1.2 - sum(arrayPixels[y][x])))
                                                                 , (((lab[y][x][0] ** 1.3 - sum(arrayPixels[y][x])) **  1.2 - sum(arrayPixels[y][x])))
                                                                 ,(((lab[y][x][0] ** 1.3 - sum(arrayPixels[y][x])) **  1.2 - sum(arrayPixels[y][x])))), thickness=-1)
                        elif num == 2:
                              cv2.circle(theFrame, (int(x), int(y)), radius=1,
                                                                      color=((lab[y][x][0] ** 1.4 - sum(arrayPixels[y][x]) ** 1.12 ) ** 1.3 - sum(arrayPixels[y][x]) ** 1.15
                                                                             , (lab[y][x][0] ** 1.4 - sum(arrayPixels[y][x]) ** 1.12 ) ** 1.3 - sum(arrayPixels[y][x]) ** 1.15
                                                                             ,(lab[y][x][0] ** 1.4 - sum(arrayPixels[y][x]) ** 1.12 ) ** 1.3 - sum(arrayPixels[y][x]) ** 1.15), thickness=-1)
                        elif num == 3:
                              cv2.circle(theFrame, (int(x), int(y)), radius=1,
                                                                                                color=((lab[y][x][0] ** 1.5 - sum(arrayPixels[y][x]) ** 1.22) ** 1.2 - sum(arrayPixels[y][x])
                                                                                                      , (lab[y][x][0] ** 1.5 - sum(arrayPixels[y][x]) ** 1.22) ** 1.2 - sum(arrayPixels[y][x])
                                                                                                      ,(lab[y][x][0] ** 1.5 - sum(arrayPixels[y][x]) ** 1.22) ** 1.2 - sum(arrayPixels[y][x])), thickness=-1)
               """
"""  
if num == 1:
                             cv2.circle(theFrame, (int(x), int(y)), radius=1,
                                                          color=(0
                                                                 , 0
                                                                 ,(((lab[y][x][0] ** 1.3 - sum(arrayPixels[y][x])) **  1.2 - sum(arrayPixels[y][x])))), thickness=-1)
                        elif num == 2:
                              cv2.circle(theFrame, (int(x), int(y)), radius=1,
                                                                      color=(0
                                                                             , 0
                                                                             ,(lab[y][x][0] ** 1.4 - sum(arrayPixels[y][x]) ** 1.12 ) ** 1.3 - sum(arrayPixels[y][x]) ** 1.15), thickness=-1)
                        elif num == 3:
                              cv2.circle(theFrame, (int(x), int(y)), radius=1,
                                                                                                color=(0
                                                                                                      , 0
                                                                                                      ,(lab[y][x][0] ** 1.5 - sum(arrayPixels[y][x]) ** 1.22) ** 1.2 - sum(arrayPixels[y][x])), thickness=-1)
                  except Exception as e:
                        pass
      return theFrame
"""

"""cv2.circle(theFrame, (int(x), int(y)), radius=1,
                                              color=(((lab[y][x][0] ** 1.3 - sum(arrayPixels[y][x]) * 1.3) **  1.3 - sum(arrayPixels[y][x]))
                                                     , ((lab[y][x][1] ** 1.3 - sum(arrayPixels[y][x])* 1.3) ** 1.3 - sum(arrayPixels[y][x]))
                                                     ,((lab[y][x][2] ** 1.3 - sum(arrayPixels[y][x])* 1.3) **  1.3 - sum(arrayPixels[y][x]))), thickness=-1)"""
app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
FRAMES_FOLDER = "frames"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER



@app.route('/')
def index1():
            print('start...')
            #fillDicts()
            """image = cv2.imread('sh.jpeg')
            Print.print(image.copy() , [] , 'd4' , 'd' , 'd')

            image1 = getTheFilter1(1 , image.copy())
            Print.print(image1.copy() , [] , 'd' , 'd' , 'd')
            image2 = getTheFilter2(2 , image.copy())
            Print.print(image2.copy() , [] , 'd' , 'd' , 'd1')
            image3 = getTheFilter3(3 , image.copy())
            Print.print(image3.copy() , [] , 'd' , 'd' , 'd2')
            image4 = getTheFilter4(4 , image.copy())
            Print.print(image4.copy() , [] , 'd' , 'd' , 'd3')
            image1 = getTheFilter5(5 , image.copy())
            Print.print(image1.copy() , [] , 'd' , 'd' , 'd')"""
            print('loaded.')
            return render_template('r.html')

app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024


# ==================================
# פונקציה לקבלת תמונה
# ==================================

def receive_image(filter_name):

    if "image" not in request.files:
        return jsonify({
            "success": False,
            "error": "No image received"
        }), 400

    image_file = request.files["image"]

    if image_file.filename == "":
        return jsonify({
            "success": False,
            "error": "No file selected"
        }), 400

    if not image_file.mimetype.startswith("image/"):
        return jsonify({
            "success": False,
            "error": "File must be an image"
        }), 400

    try:
        image = Image.open(image_file.stream)
        image.verify()

        print(
            f"{filter_name} received: "
            f"{image_file.filename}"
        )

        return jsonify({
            "success": True,
            "message": f"{filter_name} received successfully"
        })

    except Exception:
        return jsonify({
            "success": False,
            "error": "Invalid image"
        }), 400


# ==================================
# Route 1
# ==================================

@app.route("/api/filter1", methods=["POST"])
def filter1():
      try:
            if "image" not in request.files:
                  return jsonify({
                        "success": False,
                        "error": "No image received"
                  }), 400

            image_file = request.files["image"]

            if image_file.filename == "":
                  return jsonify({
                        "success": False,
                        "error": "No file selected"
                  }), 400

            

            # פתיחת התמונה
            
            # קבלת התמונה מה-Frontend
            image_bytes = request.files["image"].read()

            # המרה למערך NumPy
            image_array = np.frombuffer(image_bytes, np.uint8)

            # פענוח התמונה כמו imread
            image = cv2.imdecode(
            image_array,
            cv2.IMREAD_COLOR
            )
            print("Filter 1 applied successfully")
            result = getTheFilter1(1 , image)
            success, encoded_image = cv2.imencode('.png', result)
            # החזרת התמונה המעובדת
            return send_file(
                  io.BytesIO(encoded_image.tobytes()),
                  mimetype="image/png",
                  download_name="filter3.png"
            )
      except Exception as e:
            pass

      
# ==================================
# Route 2
# ==================================

@app.route("/api/filter2", methods=["POST"])
def filter2():
      try:
            if "image" not in request.files:
                  return jsonify({
                        "success": False,
                        "error": "No image received"
                  }), 400

            image_file = request.files["image"]

            if image_file.filename == "":
                  return jsonify({
                        "success": False,
                        "error": "No file selected"
                  }), 400
      except Exception as e:
            pass

      try:

            # פתיחת התמונה
           
            # קבלת התמונה מה-Frontend
            image_bytes = request.files["image"].read()

            # המרה למערך NumPy
            image_array = np.frombuffer(image_bytes, np.uint8)

            # פענוח התמונה כמו imread
            image = cv2.imdecode(
            image_array,
            cv2.IMREAD_COLOR
            )
            print("Filter 2 applied successfully")
            result = getTheFilter2(2 , image)
            success, encoded_image = cv2.imencode('.png', result)
      # החזרת התמונה המעובדת
            return send_file(
                  io.BytesIO(encoded_image.tobytes()),
                  mimetype="image/png",
                  download_name="filter3.png"
            )

      except Exception:

        return jsonify({
            "success": False,
            "error": "Image processing failed"
        }), 400

# ==================================
# Route 3 - Black & White
# ==================================

@app.route("/api/filter3", methods=["POST"])
def filter3():
      try:
            if "image" not in request.files:
                  return jsonify({
                        "success": False,
                        "error": "No image received"
                  }), 400

            image_file = request.files["image"]

            if image_file.filename == "":
                  return jsonify({
                        "success": False,
                        "error": "No file selected"
                  }), 400

            try:

                  # פתיחת התמונה
            
                  # קבלת התמונה מה-Frontend
                  image_bytes = request.files["image"].read()

                  # המרה למערך NumPy
                  image_array = np.frombuffer(image_bytes, np.uint8)

                  # פענוח התמונה כמו imread
                  image = cv2.imdecode(
                  image_array,
                  cv2.IMREAD_COLOR
                  )
                  print("Filter 3 applied successfully")
                  result = getTheFilter3(3 , image)
                  success, encoded_image = cv2.imencode('.png', result)
            # החזרת התמונה המעובדת
                  return send_file(
                        io.BytesIO(encoded_image.tobytes()),
                        mimetype="image/png",
                        download_name="filter3.png"
                  )

            except Exception:

                  return jsonify({
                  "success": False,
                  "error": "Image processing failed"
                  }), 400
      except Exception as e:
            pass



@app.route("/api/filter4", methods=["POST"])
def filter4():
      try:
            if "image" not in request.files:
                  return jsonify({
                        "success": False,
                        "error": "No image received"
                  }), 400

            image_file = request.files["image"]

            if image_file.filename == "":
                  return jsonify({
                        "success": False,
                        "error": "No file selected"
                  }), 400
      except Exception as e:
      
              return jsonify({
                  "success": False,
                  "error": "Image processing failed"
              }), 400

      try:

                  # פתיחת התמונה
            
                  # קבלת התמונה מה-Frontend
                  image_bytes = request.files["image"].read()

                  # המרה למערך NumPy
                  image_array = np.frombuffer(image_bytes, np.uint8)

                  # פענוח התמונה כמו imread
                  image = cv2.imdecode(
                  image_array,
                  cv2.IMREAD_COLOR
                  )
                  print("Filter 3 applied successfully")
                  result = getTheFilter4(4 , image)
                  success, encoded_image = cv2.imencode('.png', result)
            # החזרת התמונה המעובדת
                  return send_file(
                        io.BytesIO(encoded_image.tobytes()),
                        mimetype="image/png",
                        download_name="filter3.png"
                  )
      except Exception as e:
            pass

      


@app.route("/api/filter5", methods=["POST"])
def filter5():
      try:
            if "image" not in request.files:
                  return jsonify({
                        "success": False,
                        "error": "No image received"
                  }), 400

            image_file = request.files["image"]

            if image_file.filename == "":
                  return jsonify({
                        "success": False,
                        "error": "No file selected"
                  }), 400
      except Exception:
      
              return jsonify({
                  "success": False,
                  "error": "Image processing failed"
              }), 400

      try:

            # פתיחת התמונה
           
            # קבלת התמונה מה-Frontend
            image_bytes = request.files["image"].read()

            # המרה למערך NumPy
            image_array = np.frombuffer(image_bytes, np.uint8)

            # פענוח התמונה כמו imread
            image = cv2.imdecode(
            image_array,
            cv2.IMREAD_COLOR
            )
            print("Filter 3 applied successfully")
            result = getTheFilter5(5 , image)
            success, encoded_image = cv2.imencode('.png', result)
        # החזרת התמונה המעובדת
            return send_file(
                  io.BytesIO(encoded_image.tobytes()),
                  mimetype="image/png",
                  download_name="filter3.png"
            )

      except Exception:

        return jsonify({
            "success": False,
            "error": "Image processing failed"
        }), 400



# ==================================
# Error handling
# ==================================

@app.errorhandler(413)
def file_too_large(error):

    return jsonify({
        "success": False,
        "error": "Image is too large. Maximum size is 10MB"
    }), 413


# ==================================
# Start server
# ==================================

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=3000,
        debug=True
    )
    