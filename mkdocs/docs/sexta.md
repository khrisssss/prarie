## Calimont

At first, I struggled to understand how the different files in the note‑taking application worked together, even after asking classmates for help. Little by little, and with explanations from others as well as support from Copilot, I began to understand the overall logic of the program.

I will explain what each fie does  
how they conect or communicate   
What happen when you click "PUSH BUTTON"  



|             | File        | Responsibility                                      |
|-------------|-------------|-----------------------------------------------------|
| Model       | model.js    | Stores the data (notes) and updates it  (UPDATE THE DATA)            |
| View        | view.js     | Creates and updates the HTML on the page  (UPDATE THE SCREEN)       |
| Controller  | control.js  | Listens to user actions and connects View ↔ Model   (CONNECTOR)|
| HTML        | app.html    | The structure of the page and script loading        |
Model = data, View = visuals, Controller = logic between them.

!!! box "Explanation"

    The HTML file (app.html) defines the basic structure of the page. It includes a “Plus” button (id="plus") that the user can click to create a new note, and a div with the id "calepin" that serves as a container where all notes will be displayed. At the end of the HTML, three JavaScript files are loaded in the following order: model.js, view.js, and control.js. This order is important because the controller needs to access the Model and View objects that are defined earlier.

    The Model is implemented in model.js. It contains an array called notes that stores all notes created by the user. Each note is represented as an object with two properties: an id and a content string. The model exposes two main methods: addNewNote and closeNote. When addNewNote is called, it creates a new note object, assigns it a unique id based on the current length of the notes array, pushes it into the array, and then calls View.addNote(newNote) so that the View can display it on the screen. When closeNote(id, text) is called, the model updates the content of the corresponding note and then calls View.disableNote(note) to update the visual state of that note.

    The View is implemented in view.js. Its role is to create and modify the HTML elements that the user sees. The method addNote(note) dynamically builds a note “card” using document.createElement. It creates a div for the note, a title showing the note id, a textarea where the user can type their note, and a “Validate” button. The “Validate” button is connected to the controller through an event listener: validBtn.addEventListener('click', Control.validateNote). Finally, the note card is added to the page inside the calepin container. The method disableNote(note) is used when a note is validated. It finds the corresponding card by its id, changes the style of the title to indicate success, removes the textarea and the “Validate” button, and replaces them with a simple <p> element containing the final text of the note.

    The Controller is implemented in control.js. It connects user actions to the model and the view. First, it selects the “Plus” button and registers a click event listener with PLUS_BTN.addEventListener('click', Model.addNewNote). This means that each time the user clicks on “Plus”, the controller calls the model’s addNewNote method, which creates a new note and instructs the view to display it. The controller also defines a function validateNote(event), which is triggered when the user clicks the “Validate” button inside a note. This function determines which note card was clicked by inspecting the event’s target and its parent node, extracts the note’s id and the text from the textarea, and then calls Model.closeNote(noteId, noteText). In other words, the controller takes information from the user interface and passes it to the model.

    In summary, when the user clicks “Plus”, the controller calls the model to create a new note, and the model asks the view to render it. When the user clicks “Validate” on a note, the controller reads the text and note id from the page, sends them to the model, and then the model tells the view to update the display and lock the note. This clear separation of responsibilities between Model, View, and Controller makes the behavior of the application easier to follow and explain.







<div style="display: inline-block; color: #b84d7a; background-color: #ffeef6; padding: 8px 12px; border-radius: 6px;">
<b>When you open the page</b>
</div>


##### Step 1: Browser reads app.html.  

    It builds the basic page with:  

      -A big “Plus” button (id="plus")  
      -A Calepin area (id="calepin") where notes will appear.  


##### Step 2: Browser loads the JavaScript files.  

    In this order:  

      -model.js  
      -view.js  
      -control.js    
      So by the time control.js runs, both Model and View already exist.

<div style="display: inline-block; color: #b84d7a; background-color: #ffeef6; padding: 8px 12px; border-radius: 6px;">
<b>What the controller sets up  </b>
</div>

##### Step 3: Controller finds the Plus button  

```javascript 
const PLUS_BTN = document.getElementById('plus');
```

##### Step 4: Controller listens for clicks on Plus.

```javascript
PLUS_BTN.addEventListener('click', Model.addNewNote);
```

Meaning: whenever the user clicks the Plus button, Model.addNewNote() will be called.

##### Step 5: Controller also prepares a function for “Validate” buttons (but those buttons don’t exist yet).
The function is:

```javascript
var Control = {
  validateNote: function(event){
    var noteId = event.target.parentNode.id;
    var noteText = event.target.parentNode.childNodes[1].value;
    Model.closeNote(noteId, noteText);
  }
};
```

It will be used later by the View when it creates each note.


<div style="display: inline-block; color: #b84d7a; background-color: #ffeef6; padding: 8px 12px; border-radius: 6px;">
<b>When you click “Plus” </b>
</div>


##### Step 6: You click the Plus button.  
The event listener calls Model.addNewNote().

##### Step 7: The model creates a new note object.
```javascript
var newNote = {
  id: Model.notes.length,
  content: ""
};
```

id is the position in the notes array (0, 1, 2…).
content is empty for now.

##### Step 8: The model saves this note in its array.
Model.notes.push(newNote);
##### Step 9: The model asks the view to display the note.
View.addNote(newNote);

##### Step 10: The view builds the HTML for the note.

It creates:

A ==div== card with the note’s ==id==
A ==h2== title like ==#0==, ==#1==, etc.
A ==textarea== for you to type text

A “Validate” button
Important: the view connects the “Validate” button to the controller’s function:
```javascript
validBtn.addEventListener('click', Control.validateNote);
```
##### Step 11: The view adds the note to the page.
```javascript
CALEPIN.appendChild(noteHTML);
```
Now you see the note card on screen.

<div style="display: inline-block; color: #b84d7a; background-color: #ffeef6; padding: 8px 12px; border-radius: 6px;">
<b>When you click “Validate” on a note</b>
</div>


##### Step 12: You type some text and click “Validate.”  
The event listener on the button calls Control.validateNote(event).
##### Step 13: The controller finds which note was clicked.
```javascript
var noteId = event.target.parentNode.id;
```





## Sequence Diagrams

```mermaid
sequenceDiagram
    actor U as User
    participant H as HTML (app.html)
    participant C as Controller (control.js)
    participant M as Model (model.js)
    participant V as View (view.js)

    U->>H: Open page in browser
    H->>C: Load scripts (Model, View, Controller)

    U->>C: Click "Plus" button
    C->>M: Model.addNewNote()
    M->>M: Create new note {id, content}
    M->>V: View.addNote(newNote)
    V->>H: Create and display note card

    U->>C: Click "Validate" button in a note
    C->>C: Control.validateNote(event)<br/>• get note id<br/>• get textarea text
    C->>M: Model.closeNote(id, text)
    M->>M: Save text in notes[id].content
    M->>V: View.disableNote(note)
    V->>H: Update note<br/>• remove textarea + button<br/>• show final text


```





```mermaid
flowchart TD

    %% --- LEFT SIDE: FLOWCHART ---
    subgraph FLOW["I'ts me the user"]
     Z["What's on my screen?:\n\n- A 'Plus' button that is id plus \n id calepin which is H for f12 \n- An empty #calepin area\n- No notes yet"] --> A

        A["User clicks 'Plus'"] --> B["Controller hears click"]
        B --> C["Model.addNewNote()"]
        C --> D["Create new note object\nid = notes.length, content empty"]
        D --> E["Push note into Model.notes"]
        E --> F["View.addNote(newNote)"]
        F --> G["View builds HTML card\ntitle + textarea + Validate button"]
        G --> H["Note card appears in #calepin"]

        H --> I["User types text and clicks 'Validate'"]
        I --> J["Control.validateNote(event)"]
        J --> K["Get note id from parent div"]
        K --> L["Get textarea value"]
        L --> M["Model.closeNote(id, text)"]
        M --> N["Save text in Model.notes[id].content"]
        N --> O["View.disableNote(note)"]
        O --> P["View removes textarea and button\nand shows final text in p tag"]
    end

    %% --- RIGHT SIDE: SCREEN + FUNCTIONS ---
    subgraph INFO["What do i see on my screen ? + Functions (F12)"]
        Z1["SCREEN:\n- A Plus button\n- Empty #calepin area\n- When adding: a card with title + textarea + Validate button\n- After validation: final text in <p>"]

        Z2["FUNCTIONS USED:\nController.js:\n- addNewNote()\n- validateNote(event)\n\nModel.js:\n- addNewNote()\n- closeNote(id, text)\n\nView.js:\n- addNote()\n- disableNote()"]
    end

    %% --- LINK BOTH BLOCKS ---
    FLOW --> INFO
```









