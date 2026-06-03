from aiogram import Router, F
from aiogram.types import Message, ReplyKeyboardRemove
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State

register_router = Router()  

class RegisterState(StatesGroup):
    name = State()
    surname = State()  
    age = State()
    number = State()

@register_router.message(F.text == "Register")
async def register_handler(msg: Message, state: FSMContext):
    await msg.answer("Registratsiyadan o'tish uchun ismingizni kiriting:", reply_markup=ReplyKeyboardRemove())
    await state.set_state(RegisterState.name)

@register_router.message(RegisterState.name)
async def get_name(msg: Message, state: FSMContext):
    await state.update_data(name=msg.text)
    await msg.answer("Familiyangizni kiriting:")
    await state.set_state(RegisterState.surname)

@register_router.message(RegisterState.surname)
async def get_surname(msg: Message, state: FSMContext):
    await state.update_data(surname=msg.text)
    await msg.answer("Yoshingizni kiriting:")
    await state.set_state(RegisterState.age)

@register_router.message(RegisterState.age)
async def get_age(msg: Message, state: FSMContext):
    await state.update_data(age=msg.text)
    await msg.answer("Telefon raqamingizni kiriting:")
    await state.set_state(RegisterState.number)

@register_router.message(RegisterState.number)
async def get_number(msg: Message, state: FSMContext):
    await state.update_data(number=msg.text)
    
    user_data = await state.get_data()
    9
    matn = (
        f"Ro'yxatdan o'tdingiz!\n\n"
        f"Ism: {user_data.get('name')}\n"
        f"Familiya: {user_data.get('surname')}\n"
        f"Yosh: {user_data.get('age')}\n"
        f"Telefon: {user_data.get('number')}"
    )
    
    await msg.answer(matn)
    await state.clear() 
    