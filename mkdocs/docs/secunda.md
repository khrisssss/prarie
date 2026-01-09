## How I Created My MkDocs Documentation Site

### Prerequisites
Before starting, I made sure the following tools were installed


<style>
.animated-box {
  width: 180px;          /* smaller width */
  padding: 12px;         /* smaller padding */
  border-radius: 8px;
  background: #f5f5f5;
  border: 2px solid #4a90e2;
  font-weight: bold;
  text-align: center;
  font-size: 14px;       /* smaller text */
  animation: pulse 2s infinite ease-in-out;
}

/* Animation */
@keyframes pulse {
  0%   { transform: scale(1);   box-shadow: 0 0 4px #4a90e2; }
  50%  { transform: scale(1.03); box-shadow: 0 0 10px #4a90e2; }
  100% { transform: scale(1);   box-shadow: 0 0 4px #4a90e2; }
}
</style>

<div class="animated-box">
  Python<br>
  pip<br>
  VS Code<br>
  GitHub
</div>





<h1 style="font-size: 2.2em; color: #3F51B5; font-weight: bold;">
Steps on creating MkDocs
</h1>


<div style="color: white; background-color: #3F51B5; padding: 8px; border-radius: 6px;">
<b>1. Create a new MkDocs project</b>
</div>


    ```bash
    mkdocs new mkdocs
    ```
!!! note 
    This creates a folder named mkdocs with:  
    ==- mkdocs.yml==  
    ==- docs/index.md==  



<div style="color: white; background-color: #3F51B5; padding: 8px; border-radius: 6px;">
<b>2.Go inside the project</b>
</div>



    ```bash
    cd mkdocs
    ```



<div style="color: white; background-color: #3F51B5; padding: 8px; border-radius: 6px;">
<b>3.Install the MkDocs Material theme</b>
</div>


    ```bash
    pip install mkdocs-material
    ```


<div style="color: white; background-color: #3F51B5; padding: 8px; border-radius: 6px;">
<b>4. Create and activate a virtual environment</b>
</div>






    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```
!!! note 
    This keeps your MkDocs installation clean and isolated.


<div style="color: white; background-color: #3F51B5; padding: 8px; border-radius: 6px;">
<b>5. Start the MkDocs development server</b>
</div>




    Once inside the directory containing mkdocs.yml, I launched the live preview server:

    ```bash
    mkdocs serve
    ```
    Your site is now visible at:

    ``` site 
    http://127.0.0.1:8000
    ``` 


<h1 style="font-size: 2.2em; color: #3F51B5; font-weight: bold;">
Publish site to GitHub Pages
</h1>


<div style="color: white; background-color: #3F51B5; padding: 8px; border-radius: 6px;">
<b>1. Start the MkDocs development server</b>
</div>




    ```bash
    git init
    ```

5. Start the MkDocs development server.
    Once inside the directory containing mkdocs.yml, I launched the live preview server:

    ```bash
    mkdocs serve
    ```

<h1 style="font-size: 2.2em; color: #3F51B5; font-weight: bold;">
How to update my MkDocs
</h1>


1. Open your VSCode 
2. Do some changes on your documents. Whe you are finish 
go to your vscode terminal and to see if the mkdocs site is good run mkdocs serve 
click the link 


<h1 style="font-size: 2.2em; color: #3F51B5; font-weight: bold;">
How to Update my Existing File on GitHub Repository
</h1>


1. Check if you have already a repo. See what changed.
If it shows things like “On branch main”, it’s already a repo. 


    ```bash
   git status
    ```

2. Add your changes

    ```bash
    git add *
    ```

3. Commit with a message

    ```bash
    git commit -m "added new file"
    ```    
4. Push to GitHub

    ``` bash
    git push origin main
    ```
    or 
    ```bash
    git push origin master 
    ```
    
