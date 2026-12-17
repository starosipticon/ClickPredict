from pathlib import Path
import gradio as gr
from PIL import Image
from clickpredict.analysis import analyze_image
from clickpredict.feedback import record_choice, ACTIONS
from clickpredict.style import css

samples = Path(__file__).resolve().parent / 'examples'

def load_example(filename, video_title):
    with Image.open(samples / filename) as img:
        return img.convert("RGB"), video_title, False

def build_app():
    with gr.Blocks() as demo:
        gr.Markdown('ДГТУ / КТ2 / 2026\n# ClickPredict\nАнализ обложек YouTube · alpha-версия', elem_id='cp-header')
        result_state=gr.State(None)
        with gr.Row():
            with gr.Column(elem_id="cp-input"):
                image=gr.Image(type='pil',label='Обложка')
                title=gr.Textbox(label='Название видео')
                rights=gr.Checkbox(label='Подтверждаю право использования')
                run=gr.Button('Анализировать',variant='primary',elem_id='cp-run')
                gr.Markdown("### Демонстрационные обложки")
                with gr.Row():
                    for filename, caption, video_title in [
                        ("gaming.png", "Игровая", "BUILD YOUR PC"),
                        ("tech.png", "Технологическая", "TECH REVIEW"),
                        ("dark.png", "Низкоконтрастная", "MY NEW VIDEO"),
                    ]:
                        button = gr.Button(caption)
                        button.click(
                            lambda f=filename, t=video_title: load_example(f, t),
                            inputs=None, outputs=[image, title, rights],
                            api_name=filename.removesuffix(".png"),
                        )
            with gr.Column(elem_id="cp-result"):
                output=gr.Markdown('Загрузите обложку или выберите пример.',elem_id='cp-output')
                action=gr.Radio(list(ACTIONS),label='Оцените результат анализа',value='Принять рекомендации')
                submit=gr.Button('Сохранить решение',elem_id='cp-save')
                status=gr.Textbox(label='Статус',interactive=False)
        run.click(analyze_image,[image,title,rights],[output,result_state])
        submit.click(record_choice,[result_state,action],status)
    return demo

if __name__ == "__main__":
    demo = build_app()
    demo.launch(share=True, server_name="127.0.0.1", theme=gr.themes.Base(primary_hue='red',neutral_hue='slate').set(body_background_fill='#12161c',body_background_fill_dark='#12161c',body_text_color='#f1f4f8',body_text_color_dark='#f1f4f8',block_background_fill='#202731',block_background_fill_dark='#202731',input_background_fill='#2b333e',input_background_fill_dark='#2b333e'), css=css)from pathlib import Path
import gradio as gr
from clickpredict.analysis import analyze_image
from clickpredict.feedback import record_choice, ACTIONS
from clickpredict.style import css

samples = Path(__file__).resolve().parent / 'examples'

def build_app():
    with gr.Blocks() as demo:
        gr.Markdown('ДГТУ / КТ2 / 2026\n# ClickPredict\nАнализ обложек YouTube · alpha-версия', elem_id='cp-header')
        result_state=gr.State(None)
        with gr.Row():
            with gr.Column(elem_id="cp-input"):
                image=gr.Image(type='pil',label='Обложка')
                title=gr.Textbox(label='Название видео')
                rights=gr.Checkbox(label='Подтверждаю право использования')
                run=gr.Button('Анализировать',variant='primary',elem_id='cp-run')
                gr.Examples(
                    examples=[
                    [str(samples / "gaming.png"), "BUILD YOUR PC", False],
                    [str(samples / "tech.png"), "TECH REVIEW", False],
                    [str(samples / "dark.png"), "MY NEW VIDEO", False]
                    ],
                    inputs=[image, title, rights],
                    cache_examples=False,
                    label="Демонстрационные обложки"
                    )
            with gr.Column(elem_id="cp-result"):
                output=gr.Markdown('Загрузите обложку или выберите пример.',elem_id='cp-output')
                action=gr.Radio(list(ACTIONS),label='Оцените результат анализа',value='Принять рекомендации')
                submit=gr.Button('Сохранить решение',elem_id='cp-save')
                status=gr.Textbox(label='Статус',interactive=False)
        run.click(analyze_image,[image,title,rights],[output,result_state])
        submit.click(record_choice,[result_state,action],status)
    return demo

if __name__ == "__main__":
    demo = build_app()
    demo.launch(share=True, server_name="127.0.0.1", allowed_paths=[str(samples)], theme=gr.themes.Base(primary_hue='red',neutral_hue='slate').set(body_background_fill='#12161c',body_background_fill_dark='#12161c',body_text_color='#f1f4f8',body_text_color_dark='#f1f4f8',block_background_fill='#202731',block_background_fill_dark='#202731',input_background_fill='#2b333e',input_background_fill_dark='#2b333e'), css=css)
