from flask_wtf import FlaskForm
from wtforms import StringField, SelectField, BooleanField, SubmitField
from wtforms.validators import DataRequired
from booksdb import BooksDB

class SearchWTF(FlaskForm):
    myoptions = [(None, "Choose your Search Type"), ('byAuthor','By Author'),('byTitle','By Title'),
                 ('byPublisher','By Publisher')]
    search_choice = SelectField("SearchChoice", choices=myoptions,validators=[DataRequired()] )

class ByAuthorIdWTF(FlaskForm):
    mydb = BooksDB()
    authors = mydb.getauthors()
    author_choice = SelectField("AuthorChoice", choices=authors)

class ByPublisherIdWTF(FlaskForm):
    mydb = BooksDB()
    publishers = mydb.getpublishers()  # returns list of publisher_id and publisher_name
    publisher_choice = SelectField("Publisher", choices=publishers, coerce=int)
    submit = SubmitField("Search")

class ByTitleWTF(FlaskForm):
    title_text = StringField("Enter part of title:")
    submit = SubmitField("Search")