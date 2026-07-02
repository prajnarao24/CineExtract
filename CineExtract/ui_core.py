import streamlit as st
from dotenv import load_dotenv
from pydantic import BaseModel
from typing import List, Optional
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_mistralai import ChatMistralAI

load_dotenv()

model = ChatMistralAI(model="mistral-small-2506")

class Movie(BaseModel):
    title: str
    release_year: Optional[int]
    genre: List[str]
    director: Optional[str]
    cast: List[str]
    rating: Optional[float]
    summary: str

parser = PydanticOutputParser(pydantic_object=Movie)

prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
Extract the movie information from the paragraph.

Return ONLY a valid JSON object.

{format_instructions}
"""
    ),
    (
        "human",
        "{paragraph}"
    )
])

st.title("Movie Information Extractor")

paragraph = st.text_area("Enter Movie Paragraph", height=250)

if st.button("Extract"):
    if paragraph.strip():

        final_prompt = prompt.invoke({
            "paragraph": paragraph,
            "format_instructions": parser.get_format_instructions()
        })

        response = model.invoke(final_prompt)

        movie = parser.parse(response.content)

        st.write(movie)

    else:
        st.warning("Please enter a paragraph")