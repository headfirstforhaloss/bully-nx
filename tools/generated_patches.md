# Parches manuales en app/generated (git los ignora; reaplicar si se regenera)

Bug del recompilador: en tablas de salto por rand() (bl 0x8289f3f0; divw; lwzx; bctr) elige el registro equivocado como indice (r3 en vez de r11).

1) renut_recomp.133.cpp, funcion sub_8235E420: en el switch que lleva "case 0: goto loc_8235E4B8;", cambiar switch (ctx.r3.u32) por switch (ctx.r11.u32)
2) renut_recomp.40.cpp (~linea 6768): en el switch que lleva "case 0: goto loc_8234C9CC;", cambiar switch (ctx.r3.u32) por switch (ctx.r11.u32)

Un escaneo de los 807 switch generados no encontro otros casos.
