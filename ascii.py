import pygame
from numba import njit
import numpy
import cv2
from loguru import logger
logger.add('C:\\Users\\ratka\\PycharmProjects\\4курс\\ascii_converter\\ascii.log')
class Art_converter:
    def __init__(self, path = 'dog.jpg',font_size = 12):
        self.path = path
        pygame.init()
        self.image = self.get_image()
        logger.debug(self.image)
        self.RES = self.width, self.height = self.image.shape[0], self.image.shape[1]
        print(self.RES)
        print(self.width,self.height)
        self.screen = pygame.display.set_mode(self.RES)
        self.clock = pygame.time.Clock()
        self.ASCII_CHARS = ' .",:!;~+-xmo*#W&8@'
        self.font_size = font_size
        self.ASCII_COEF = 255 // (len(self.ASCII_CHARS) - 1)
        self.font = pygame.font.SysFont('Consolas', self.font_size, True)
        self.char_step = int(self.font_size * 0.6)
        self.RENDERED_ASCII_CHARS = [self.font.render(char, False, 'white') for char in self.ASCII_CHARS]
        self.draw()

        logger.success('Инициализация класса Art_converter')

    def draw(self):
        #cv2.imshow('Picture', self.cv2_image)
        #pygame.surfarray.blit_array(self.screen, self.image)
        self.screen.fill('black')
        self.draw_converted_image()
        logger.warning('Изображение выводится наклонёным и в негативе')
    def get_image(self):
        self.cv2_image = cv2.imread(self.path)
        cv2_image_rotated = cv2.transpose(self.cv2_image)
        cv2_image = cv2.cvtColor(cv2_image_rotated, cv2.COLOR_BGR2GRAY)
        return cv2_image

    def draw_converted_image(self):
        char_indices = self.image//self.ASCII_COEF
        for x in range(0, self.width, self.char_step):
            for y in range(0,self.height, self.char_step):
                char_index = char_indices[x,y]
                if char_index:
                    self.screen.blit(self.RENDERED_ASCII_CHARS[char_index], (x,y))


    def run(self):
        logger.info('Запуск программы при помощи pygame экрана')
        while True:
            events = pygame.event.get()
            for event in events:
                if event.type == pygame.QUIT:
                    exit()
            pygame.display.flip()
            self.clock.tick(1)



if __name__ == '__main__':
    art_converter = Art_converter()
    logger.info('Создание эксемпляра класса Art_converter')
    art_converter.run()



