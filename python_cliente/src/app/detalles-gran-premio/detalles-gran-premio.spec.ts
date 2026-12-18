import { ComponentFixture, TestBed } from '@angular/core/testing';
import { DetallesGranPremio } from './detalles-gran-premio';

describe('DetallesGranPremio', () => {
  let component: DetallesGranPremio;
  let fixture: ComponentFixture<DetallesGranPremio>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [DetallesGranPremio],
    }).compileComponents();

    fixture = TestBed.createComponent(DetallesGranPremio);
    component = fixture.componentInstance;
    await fixture.whenStable();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
