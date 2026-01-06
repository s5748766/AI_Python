#include <stdio.h>
#include <stdlib.h>
#include "convnet.h"  // run_convnet 함수 선언이 들어있음

int main() {
    int image[784];
    unsigned int class_indices[1]; // BATCH_SIZE = 1

    // 1. 파일 열기 (0_0.txt)
    FILE *fp = fopen("0_0.txt", "r");
    if (fp == NULL) {
        printf("ERROR: '0_0.txt' 파일을 찾을 수 없습니다.\n");
        printf("프로젝트 폴더 안에 0_0.txt 파일을 넣어주세요.\n");
        return -1;
    }

    // 2. 데이터 읽기 및 전처리 (Hex -> Int -> Q16.16 Fixed Point)
    // 하드웨어와 조건을 맞추기 위해 '<< 16'을 해줍니다.
    int val;
    int i;
    for (i = 0; i < 784; i++) {
        if (fscanf(fp, "%x", &val) != 1) { // 16진수로 읽기
            break;
        }
        image[i] = val << 16; // ★ 중요: 하드웨어 입력과 동일하게 16비트 Shift
    }
    fclose(fp);
    printf("Image Loaded. Running ConvNet...\n\n");

    // 3. CNN 실행
    // (이 함수 안에서 우리가 추가한 printf가 L1 결과를 출력할 것입니다)
    run_convnet(image, class_indices);

    printf("\nExecution Finished.\n");
    return 0;
}
