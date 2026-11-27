package mn.edu.must.sqat;

import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

/** B2 only: boundary/value tests added after exact assertions B1 have been measured. */
class ScholarshipCalculatorBoundaryTest {
    private ScholarshipCalculator calc;

    @BeforeEach
    void setUp() { calc = new ScholarshipCalculator(); }

    @Test
    void grade_exactThresholds() {
        assertEquals("A", calc.letterGrade(90));
        assertEquals("B", calc.letterGrade(80));
        assertEquals("C", calc.letterGrade(70));
        assertEquals("D", calc.letterGrade(60));
        assertEquals("F", calc.letterGrade(0));
        assertEquals("A", calc.letterGrade(100));
    }

    @Test
    void grade_justBelowThresholds() {
        assertEquals("B", calc.letterGrade(89.99));
        assertEquals("C", calc.letterGrade(79.99));
        assertEquals("D", calc.letterGrade(69.99));
        assertEquals("F", calc.letterGrade(59.99));
    }

    @Test
    void grade_invalidJustOutsideBounds() {
        assertThrows(IllegalArgumentException.class, () -> calc.letterGrade(-0.01));
        assertThrows(IllegalArgumentException.class, () -> calc.letterGrade(100.01));
    }

    @Test
    void gpa_eachLetterAndDefaultBranches() {
        assertEquals(4.0, calc.gpa(new double[]{95}), 1e-9);
        assertEquals(3.0, calc.gpa(new double[]{85}), 1e-9);
        assertEquals(2.0, calc.gpa(new double[]{75}), 1e-9);
        assertEquals(1.0, calc.gpa(new double[]{65}), 1e-9);
        assertEquals(0.0, calc.gpa(new double[]{15}), 1e-9);
    }

    @Test
    void gpa_averageAllLetterGrades() {
        assertEquals(2.0, calc.gpa(new double[]{90, 80, 70, 60, 0}), 1e-9);
        assertEquals(1.5, calc.gpa(new double[]{89.99,79.99,69.99,59.99}), 1e-9);
        assertEquals(3.0, calc.gpa(new double[]{90, 90, 80, 60}), 1e-9);
    }

    @Test
    void gpa_rejectInvalidGradeInsideSequence() {
        assertThrows(IllegalArgumentException.class, () -> calc.gpa(new double[]{-0.01,90}));
        assertThrows(IllegalArgumentException.class, () -> calc.gpa(new double[]{90,100.01}));
        assertThrows(IllegalArgumentException.class, () -> calc.gpa(new double[]{90,-1,60}));
    }

    @Test
    void scholarship_topBoundaryExact38And15() {
        assertEquals(100, calc.scholarship(3.8,15,false));
        assertEquals(100, calc.scholarship(4.0,15,false));
    }

    @Test
    void scholarship_topBoundaryJustBelowGpaOrCredits() {
        assertEquals(70, calc.scholarship(3.7999,15,false));
        assertEquals(70, calc.scholarship(3.8,14,false));
        assertEquals(70, calc.scholarship(4.0,14,false));
    }

    @Test
    void scholarship_middleBoundaryExact34And12() {
        assertEquals(70, calc.scholarship(3.4,12,false));
        assertEquals(70, calc.scholarship(3.8,12,false));
    }

    @Test
    void scholarship_middleBoundaryJustBelowGpaOrCredits() {
        assertEquals(50, calc.scholarship(3.3999,12,false));
        assertEquals(50, calc.scholarship(3.4,11,false));
        assertEquals(50, calc.scholarship(3.8,11,false));
    }

    @Test
    void scholarship_lowBoundaryExact3AndJustBelow() {
        assertEquals(50, calc.scholarship(3.0,0,false));
        assertEquals(0, calc.scholarship(2.9999,30,false));
    }

    @Test
    void scholarship_inputMinMaxAreValid() {
        assertEquals(0, calc.scholarship(0.0,0,false));
        assertEquals(50, calc.scholarship(4.0,0,false));
        assertEquals(100, calc.scholarship(4.0,100,false));
    }

    @Test
    void scholarship_invalidEachInputGuard() {
        assertThrows(IllegalArgumentException.class, () -> calc.scholarship(-0.01,15,false));
        assertThrows(IllegalArgumentException.class, () -> calc.scholarship(4.01,15,false));
        assertThrows(IllegalArgumentException.class, () -> calc.scholarship(3.2,-1,false));
    }

    @Test
    void scholarship_violationAlwaysZeroWithValidInputs() {
        assertEquals(0, calc.scholarship(4.0,100,true));
        assertEquals(0, calc.scholarship(3.8,15,true));
        assertEquals(0, calc.scholarship(3.4,12,true));
        assertEquals(0, calc.scholarship(3.0,0,true));
        assertEquals(0, calc.scholarship(0.0,0,true));
    }

    @Test
    void scholarship_invalidStillThrowsBeforeViolationCheck() {
        assertThrows(IllegalArgumentException.class, () -> calc.scholarship(-1.0,20,true));
        assertThrows(IllegalArgumentException.class, () -> calc.scholarship(4.1,20,true));
        assertThrows(IllegalArgumentException.class, () -> calc.scholarship(3.9,-1,true));
    }
}
