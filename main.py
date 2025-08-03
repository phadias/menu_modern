import flet as ft
import warnings
warnings.filterwarnings("ignore", category=DeprecationWarning)

nav_icon_style: dict = {
    'color': ft.Colors.WHITE,
    'offset': ft.Offset(0,0),
    'opacity': 1,
    'animate_offset': ft.Animation(500, ft.AnimationCurve.DECELERATE),
    'animate_opacity': ft.Animation(300, ft.AnimationCurve.DECELERATE),
    # 'disable': True,
}

# navigation icon class
class NavIcon(ft.Icon):
    def __init__(self, icon_name: str, ) -> None:
        super(NavIcon, self).__init__(name=icon_name, **nav_icon_style)


nav_item_style: dict = {
    'width': 40,
    'height': 40,
    'shape': ft.BoxShape.CIRCLE
}

# Navigation item class...
class NavItem(ft.Container):
    def __init__(self, icon_name: str, text: ft.Text) -> None:
        super(NavItem, self).__init__(
            **nav_item_style,
            on_hover=self.selected
        )

        # pass the nav text instance herer...
        self.text = text

        self.y0 = ft.Offset(0,0)
        self.y1 = ft.Offset(0,-1)

        self.t0 = ft.Offset(0,1)
        self.t1 = ft.Offset(0,0)


        # Creates NavIcon instances...
        self.icon = NavIcon(icon_name)
        self.content = self.icon

    def selected(self, e):

        self.icon.offset = self.y1 if e.data == 'true' else self.y0
        self.icon.opacity = 0 if e.data == 'true' else 1
        self.text.offset= self.t1 if e.data == 'true' else self.t0
        self.text.opacity = 1 if e.data == 'true' else 0

        self.update()

        self.text.update()

nav_text_style: dict = {
    'color':ft.Colors.WHITE,
    'width': 105,
    'size': 11.5,
    'text_align': ft.TextAlign.CENTER,
    'offset': ft.Offset(0,1),
    'opacity': 0, # change ...
    'animate_offset': ft.Animation(350, ft.AnimationCurve.DECELERATE),
    'animate_opacity': ft.Animation(500, ft.AnimationCurve.DECELERATE),
}

# now create a class for the text of each icon...
class NavText(ft.Text):
    def __init__(self, value: str) -> None:
        super(NavText, self).__init__(value=value, **nav_text_style)


# row styleing...
row_style: dict = {
    'top':0,
    'bottom': 0,
    'left': 0,
    'right': 0,
    'alignment': ft.MainAxisAlignment.SPACE_AROUND,
    'vertical_alignment': ft.CrossAxisAlignment.CENTER,
    'expand': True,
}


def main(page: ft.Page):
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.bgcolor = '#E1E6ED'
    page.window.width = 500
    page.window.height = 120

    # make a list of icon names...
    icons: list = ['home', 'person', 'notifications', 'settings', 'copy']

    # make a list of text instances...

    text: list = [NavText(title.upper()) for title in icons]


    stack: ft.Stack = ft.Stack(
        expand=True,
        controls=[
            ft.Row(
                **row_style,
                spacing=0,
                controls=text
            ),
            ft.Row(
                **row_style,
                spacing=0,
                # use list compr, to creat navitem with nav icon inside
                controls=[
                    NavItem(name, text[i]) for i, name in enumerate(icons)
                ],
            )
        ]
    )

    page.add(
        ft.Container(
            width=600,
            height=55,
            shape=ft.BoxShape('rectangle'),
            border_radius=10,
            bgcolor=ft.Colors.BLACK,
            content=stack
        )
    )

ft.app(target=main)