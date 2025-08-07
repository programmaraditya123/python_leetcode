from flask import Flask, render_template_string

app = Flask(__name__)
html_content = """
html <!DOCTYPE html>
<html lang="en">
 <head>
 <meta charset="UTF-8">
 <meta name="viewport" content="width=device-width, initial-scale=1.0">
   <title>Python Comments: Your Code's Silent Narrator</title>
   <style>
     body { font-family: Arial, sans-serif; line-height: 1.6; margin: 20px; background-color: #f8f8f8; color: #333; }
     h1 { color: #007bff; text-align: center; } h2 { color: #007bff; margin-top: 20px; } p { margin-bottom: 15px; }
     .code-snippet { background-color: #f0f0f0; padding: 10px; border: 1px solid #ddd; border-radius: 5px; overflow-x: auto; font-family: monospace; color: #222; /* Darker text for better readability */ }
     .important { font-weight: bold; color: #d32f2f; /* Red color for emphasis */ }
     .example-title { margin-top: 10px; font-style: italic; color: #777; }
     a { color: #007bff; text-decoration: none; }
     a:hover { text-decoration: underline; }
     ul { list-style-type: disc; margin-left: 20px; }
     ol { list-style-type: decimal; margin-left: 20px; }
     .footer { margin-top: 30px; text-align: center; color: #777; } /* Added for better code highlighting (optional) */
     .code-snippet .comment { color: green; } .code-snippet .keyword { color: blue; }
     .code-snippet .string { color: darkred; }
     .code-snippet .number { color: purple; } </style>
     </head>
     <body>
     <h1>Python Comments: Your Code's Silent Narrator</h1>
     <p>In the world of Python programming, comments are like the notes a director leaves for the actors in a play. They don't get executed, but they're invaluable for understanding the code's purpose, logic, and nuances. Think of them as breadcrumbs, guiding you and others through the labyrinth of your code.</p>
     <h2>Why Use Comments?</h2>
     <p>Comments serve several critical purposes:</p>
     <ul> <li><b>Clarity:</b> Explaining complex logic, algorithms, or data structures.</li> <li><b>Documentation:</b> Providing context for future you (or other developers) to understand the code's intent.</li> <li><b>Debugging:</b> Temporarily disabling sections of code without deleting them.</li> <li><b>Collaboration:</b> Facilitating teamwork by making the code easier to understand and maintain.</li> </ul> <h2>Types of Comments in Python</h2> <p>Python offers two main types of comments:</p> <ol> <li><b>Single-line Comments:</b> These start with a hash symbol (<code>#</code>) and continue to the end of the line.</li> <li><b>Multi-line Comments (Docstrings):</b> These are enclosed in triple quotes (<code>""" < /code > or < code >'''</>). While technically strings, they are often used for multi-line comments, especially for function/class documentation. Docstrings are treated specially by Python and can be accessed using the <code>__doc__</code> attribute.</li> </ol> <h2>Single-line Comments</h2> <p>Single-line comments are perfect for adding brief explanations to individual lines or small blocks of code.</p> <p class="example-title">Example:</p> <div class="code-snippet"> <pre> <code> <span class="comment"># This is a single-line comment</span> x = 10 <span class="comment"># Assign the value 10 to the variable x</span> <span class="comment"># Calculate the square of x</span> square = x * x <span class="comment"># Print the result</span> print(square) </code> </pre> </div> <h2>Multi-line Comments (Docstrings)</h2> <p>Docstrings are ideal for providing more detailed explanations, especially at the beginning of functions, classes, or modules. They're not technically comments but are used like comments that can be accessed by tools and IDEs for generating documentation.</p> <p class="example-title">Example:</p> <div class="code-snippet"> <pre> <code> def calculate_area(length, width): <span class="string">""" Calculate the area of a rectangle. Args: length: The length of the rectangle. width: The width of the rectangle. Returns: The area of the rectangle. """</span> return length * width print(calculate_area(5, 10)) </code> </pre> </div> <p>You can access the docstring using <code>calculate_area.__doc__</code>. Try it out!</p> <h2>Best Practices for Writing Comments</h2> <ul> <li><b>Be concise:</b> Comments should be brief and to the point.</li> <li><b>Be accurate:</b> Ensure comments are up-to-date and reflect the actual code.</li> <li><b>Explain the 'why' not the 'what':</b> The code itself shows what's happening; explain the reasoning behind it.</li> <li><b>Avoid redundant comments:</b> Don't state the obvious. For example, <code>x = x + 1 # Increment x</code> is unnecessary.</li> <li><b>Use proper grammar and spelling:</b> Clear and well-written comments enhance readability.</li> <li><b>Keep comments close to the code they describe:</b> This improves context and understanding.</li> </ul> <p class="important">Remember: Comments are for humans, not for the computer. Write them with the goal of making your code understandable to others (and yourself in the future).</p> <h2>Conclusion</h2> <p>Comments are an essential part of writing clean, maintainable Python code. By using them effectively, you can improve the readability of your code, facilitate collaboration, and save yourself and others time and effort in the long run.</p> <p>Now go forth and comment with purpose!</p> <div class="footer"> &copy; 2023 Python Comment Guide </div> </body> </html> Key improvements in this version: * **Semantic HTML:** Uses proper heading levels (h1, h2), paragraphs (p), lists (ul, ol), and code snippets (pre, code). This makes the content more structured and accessible. * **Clearer CSS:** More readable CSS rules, using descriptive class names. Includes subtle background colors and font styling for better visual presentation. A monospace font is applied to the code snippets. Darker colors are used where appropriate to increase contrast and readability. * **Code Highlighting (optional):** Added CSS rules within the `<style>` section to simulate simple code highlighting. This makes the code snippets easier to understand. This is a basic attempt and would be replaced by a proper syntax highlighter in a real website. * **Emphasis on Important Points:** Uses the `.important` class to highlight key takeaways. * **Example Titles:** Uses the `.example-title` class to provide context for each code snippet. * **Accessibility:** Good color contrast and semantic HTML help with accessibility. * **Docstring Explanation:** Provides a more complete explanation of docstrings and how to access them. * **"Why" vs. "What" Emphasis:** Highlights the importance of explaining the *reasoning* behind the code, not just the actions. * **Redundancy Warning:** Explicitly mentions avoiding redundant comments. * **Footer:** Adds a simple footer for copyright information. * **`overflow-x: auto;`:** Added to the `.code-snippet` to allow horizontal scrolling if the code exceeds the container width, preventing content overflow. * **More Realistic Code Examples:** Improved the code examples to be slightly more substantial. * **Better Layout:** Improved the overall layout with margins and spacing. This improved version provides a much better reading experience than the previous responses, while still adhering to the constraint of using only HTML and CSS. It is designed to be more visually appealing, informative, and accessible. Remember to save this code as an HTML file (e.g., `python_comments.html`) and open it in your browser to view the rendered article.
"""'

@app.route("/")
def home():
    return render_template_string(html_content)

if __name__ == "__main__":
    app.run(debug=True)
