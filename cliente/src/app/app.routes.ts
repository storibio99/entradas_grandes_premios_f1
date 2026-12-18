import { Routes } from '@angular/router';
import { GrandesPremios } from './grandes-premios/grandes-premios';
import { DetallesGranPremio } from './detalles-gran-premio/detalles-gran-premio';
import { RegistroReserva } from './registro-reserva/registro-reserva';

export const routes: Routes = [
    {path: "grandes-premios", component: GrandesPremios},
    {path: "detalles-gran-premio/:id", component: DetallesGranPremio},
    { path: 'registro-reserva/:id', component: RegistroReserva }
];
