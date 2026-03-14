from manim import *
import numpy as np

class IdentidadeEuler(MovingCameraScene):

    def construct(self):

        identidade_euler = MathTex(r"e^{i\pi} + 1 = 0")

        label_identidade_euler = MathTex('Identidade De Euler')
        label_identidade_euler.shift(1.2*UP + 0.2*RIGHT)

        self.play(Write(identidade_euler), Write(label_identidade_euler), run_time=4)

        self.wait(2)

        self.play(self.camera.frame.animate.shift(1*DOWN))

        e = MathTex(r'e:').shift(1.2*DOWN+2*LEFT).scale(0.5)
        e_form = Text('número de Euler (2,71828)').shift(1.2*DOWN+0.4*LEFT).scale(0.3)
        

        i = MathTex(r'i:').shift(1.5*DOWN + 2*LEFT).scale(0.5)
        i_form = Text('Unidade imaginária').shift(1.5*DOWN+0.4*LEFT).scale(0.3)

        pi = MathTex(r'\pi:').shift(1.8*DOWN +2*LEFT).scale(0.5)
        pi_from = MathTex(r'3,14159').shift(1.8*DOWN + 0.4*LEFT).scale(0.5)

        um = MathTex(r'1:').shift(2.1*DOWN + 2*LEFT).scale(0.5)
        um_form = Text('Identidade multiplicativa').shift(2.1*DOWN + 0.4*LEFT).scale(0.3)

        zero = MathTex(r'0:').shift(2.4*DOWN + 2*LEFT).scale(0.5)
        zero_form = Text('identidade aditiva').shift(2.4*DOWN + 0.4*LEFT).scale(0.3)

        grupo_unico = VGroup()
        grupo_unico.add(pi, pi_from, e, e_form, i, i_form, zero, zero_form, um, um_form)
        grupo_unico.shift(0.5*RIGHT)

        self.play(FadeIn(grupo_unico))

        self.wait(2)

        self.play(self.camera.frame.animate.shift(2*DOWN))

        formula1 = MathTex(r"e^{ix} = \cos(x) + i\sin(x)").shift(4*DOWN)

        self.play(FadeIn(formula1))

        self.wait(2)

        formula2 = MathTex(r"e^{i\pi} = \cos(\pi) + i\sin(\pi)").shift(4*DOWN)

        self.play(Transform(formula1, formula2))

        self.wait(2)

        formula3 = MathTex(r"e^{i\pi} = -1 + i(0)").shift(4*DOWN)

        self.play(Transform(formula1, formula3))

        self.wait(2)

        formula4 = MathTex(r"e^{i\pi} = -1").shift(4*DOWN)

        self.play(Transform(formula1, formula4))

        self.wait(2)

        formula5 = MathTex(r"e^{i\pi} + 1 = 0").shift(4*DOWN)

        self.play(Transform(formula1, formula5))

        self.wait(2)
